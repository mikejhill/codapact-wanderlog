"""The ``account`` sign-in: email and password, or a login token, exchanged for a session.

Wanderlog keeps a signed-in client in one cookie, ``connect.sid``. This plugin gets one
from the credentials saved by ``codapact-wanderlog auth login --scheme account``:

* ``email`` + ``password``: ``POST /api/user/login`` (accounts that have a password).
* ``login_token``: ``POST /api/user/loginToken/login``. Any account, including Google,
  Apple and Facebook sign-ins: create a token while signed in on wanderlog.com (see the
  README) or with ``codapact-wanderlog account create-login-token`` from another login.

The session cookie is cached in the credential store next to the fields. When Wanderlog
answers ``notLoggedIn`` the plugin signs in again once and the call is resent.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from typing import Any
from urllib.parse import urlsplit

from codapact.runtime import AuthContext, HttpRequest, response_cookies
from codapact.runtime.errors import AuthError

SCHEME = "account"
COOKIE = "connect.sid"
TRUSTED = "https://wanderlog.com"
"""The only origin a password or login token is ever sent to."""
TRUSTED_VARIABLE = "WANDERLOG_ACCOUNT_ORIGIN"
"""Override for a Wanderlog staging host; must be HTTPS."""


def _origin(url: str) -> str:
    parts = urlsplit(url)
    return f"{parts.scheme}://{parts.netloc}"


def _json(body: bytes) -> Any:
    try:
        return json.loads(body.decode("utf-8"))
    except (UnicodeDecodeError, ValueError):
        return None


def not_logged_in(body: bytes) -> bool:
    """Whether a body says the session is not signed in.

    Either Wanderlog's ``notLoggedIn`` failure, or ``GET /api/user`` answering
    ``{"success": true, "user": null}``.
    """
    if len(body) > 4096 or (b"notLoggedIn" not in body and b'"user":null' not in body):
        return False
    data = _json(body)
    if not isinstance(data, dict):
        return False
    if data.get("success") is False:
        return "notLoggedIn" in (data.get("errTypes") or [])
    return data.get("success") is True and "user" in data and data["user"] is None


def identity(fields: dict[str, str]) -> str:
    """Which credential a cached session belongs to: the account email, or a digest of
    the login token (a random value, never stored as is). Passwords are not part of it:
    a new password for the same account is still the same account."""
    if fields.get("login_token"):
        return "token:" + hashlib.sha256(fields["login_token"].encode("utf-8")).hexdigest()
    return "email:" + fields.get("email", "").strip().lower()


@dataclass
class AccountLogin:
    """Authenticator for the ``account`` scheme."""

    context: AuthContext
    fields: dict[str, str]

    @property
    def key(self) -> str:
        return self.context.session_key(SCHEME)

    def authenticate(self, request: HttpRequest, scheme: Any) -> HttpRequest:
        origin = _origin(request.url)
        session = self._cached(origin) or self._login(origin)
        headers = dict(request.headers)
        existing = headers.pop("Cookie", None) or headers.pop("cookie", None)
        jar = f"{COOKIE}={session}"
        headers["Cookie"] = f"{existing}; {jar}" if existing else jar
        return HttpRequest(request.method, request.url, headers, request.body)

    def expired(self, response: Any, scheme: Any) -> bool:
        return response.status == 200 and not_logged_in(response.body)

    def refresh(self, scheme: Any) -> bool:
        saved = self.context.store.load(self.key) or {}
        origin = str(saved.get("origin") or "")
        self.context.store.delete(self.key)
        if not origin:
            return False
        self._login(origin)
        return True

    def _cached(self, origin: str) -> str | None:
        saved = self.context.store.load(self.key) or {}
        if saved.get("origin") == origin and saved.get("identity") == identity(self.fields) and saved.get("cookie"):
            return str(saved["cookie"])
        return None

    def _trusted(self) -> str:
        configured = (self.context.environ.get(TRUSTED_VARIABLE) or TRUSTED).rstrip("/")
        if not configured.startswith("https://"):
            raise AuthError(f"{TRUSTED_VARIABLE} must be an https:// origin")
        return configured

    def _login(self, origin: str) -> str:
        trusted = self._trusted()
        if origin != trusted:
            raise AuthError(
                f"the {SCHEME} sign-in only sends credentials to {trusted}, not {origin}; "
                f"set {TRUSTED_VARIABLE} to sign in to another Wanderlog host"
            )
        token = self.fields.get("login_token")
        if token:
            path, payload = "/api/user/loginToken/login", {"loginToken": token}
        elif self.fields.get("email") and self.fields.get("password"):
            path = "/api/user/login"
            payload = {
                "email": self.fields["email"],
                "password": self.fields["password"],
                "platform": "web",
                "version": None,
                "analytics": {},
                "osVersion": None,
                "appleIDFV": None,
            }
        else:
            raise AuthError(_missing(self.context))
        request = HttpRequest(
            "POST",
            origin + path,
            {"Content-Type": "application/json", "Accept": "application/json"},
            json.dumps(payload).encode("utf-8"),
        )
        response = self.context.http.send(request)
        data = _json(response.body)
        if response.status != 200 or not isinstance(data, dict) or data.get("success") is not True:
            reason = "; ".join(str(m) for m in (data or {}).get("messages") or []) if isinstance(data, dict) else ""
            raise AuthError(
                f"Wanderlog refused the {'login token' if token else 'email and password'}"
                + (f": {reason}" if reason else f" (HTTP {response.status})")
                + f"; run {self.context.program} auth login --scheme {SCHEME}"
            )
        cookie = response_cookies(response).get(COOKIE)
        if not cookie:
            raise AuthError("Wanderlog accepted the sign-in but sent no session cookie")
        self.context.store.save(self.key, {"origin": origin, "identity": identity(self.fields), "cookie": cookie})
        return cookie


def _missing(context: AuthContext) -> str:
    prefix = f"{context.env_prefix}_{SCHEME.upper()}"
    return (
        f"{SCHEME}: set {prefix}_EMAIL and {prefix}_PASSWORD, or {prefix}_LOGIN_TOKEN, "
        f"or run {context.program} auth login --scheme {SCHEME}"
    )


def provider(context: AuthContext) -> dict[str, AccountLogin]:
    """Offer the ``account`` authenticator once an email+password or a login token is set."""
    fields = context.fields(SCHEME, required=False)
    if fields.get("login_token") or (fields.get("email") and fields.get("password")):
        return {SCHEME: AccountLogin(context, fields)}
    return {}
