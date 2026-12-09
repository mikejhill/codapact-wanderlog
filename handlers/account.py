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
"""The only origin a password, login token or the session it buys is ever sent to."""
FIELDS = ("email", "password", "login_token")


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
    if len(body) > 65536 or (b"notLoggedIn" not in body and b"null" not in body):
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
    """Authenticator for the ``account`` scheme.

    Sessions are cached per credential (``identity``) under one store entry, so
    switching between accounts or tokens never reuses another one's session, and a
    session is only ever sent to https://wanderlog.com.
    """

    context: AuthContext
    fields: dict[str, str]

    @property
    def key(self) -> str:
        return self.context.session_key(SCHEME)

    @property
    def identity(self) -> str:
        return identity(self.fields)

    def authenticate(self, request: HttpRequest, scheme: Any) -> HttpRequest:
        origin = _origin(request.url)
        if origin != TRUSTED:
            raise AuthError(
                f"the {SCHEME} sign-in only sends credentials and its session to {TRUSTED}, "
                f"not {origin}"
            )
        session = self._cached() or self._login()
        headers = dict(request.headers)
        existing = headers.pop("Cookie", None) or headers.pop("cookie", None)
        jar = f"{COOKIE}={session}"
        headers["Cookie"] = f"{existing}; {jar}" if existing else jar
        return HttpRequest(request.method, request.url, headers, request.body)

    def expired(self, response: Any, scheme: Any) -> bool:
        return response.status == 200 and not_logged_in(response.body)

    def refresh(self, scheme: Any) -> bool:
        self._forget()
        self._login()
        return True

    def _sessions(self) -> dict[str, Any]:
        saved = self.context.store.load(self.key) or {}
        sessions = saved.get("sessions")
        return dict(sessions) if isinstance(sessions, dict) else {}

    def _cached(self) -> str | None:
        entry = self._sessions().get(self.identity)
        if isinstance(entry, dict) and entry.get("cookie"):
            return str(entry["cookie"])
        return None

    def _remember(self, cookie: str) -> None:
        sessions = self._sessions()  # re-read: another process may have added its own
        sessions[self.identity] = {"cookie": cookie}
        self.context.store.save(self.key, {"origin": TRUSTED, "sessions": sessions})

    def _forget(self) -> None:
        sessions = self._sessions()
        if sessions.pop(self.identity, None) is not None:
            self.context.store.save(self.key, {"origin": TRUSTED, "sessions": sessions})

    def _login(self) -> str:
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
            TRUSTED + path,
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
        self._remember(cookie)
        return cookie


def credentials(context: AuthContext) -> dict[str, str]:
    """One complete credential from one source.

    The environment wins as a whole when it holds a login token or an email and password;
    otherwise the login saved by ``auth login``. Values are never mixed across sources,
    so a saved token cannot pair with an email from the environment.
    """
    prefix = f"{context.env_prefix}_{SCHEME.upper()}_"
    environ = {name: context.environ.get(prefix + name.upper(), "") for name in FIELDS}
    if environ["login_token"]:
        return {"login_token": environ["login_token"]}
    if environ["email"] and environ["password"]:
        return {"email": environ["email"], "password": environ["password"]}
    if any(environ.values()):
        return {}  # a partial set in the environment: refuse rather than mix with saved values
    saved = context.fields(SCHEME, required=False)
    if saved.get("login_token"):
        return {"login_token": saved["login_token"]}
    if saved.get("email") and saved.get("password"):
        return {"email": saved["email"], "password": saved["password"]}
    return {}


def _missing(context: AuthContext) -> str:
    prefix = f"{context.env_prefix}_{SCHEME.upper()}"
    return (
        f"{SCHEME}: set {prefix}_EMAIL and {prefix}_PASSWORD, or {prefix}_LOGIN_TOKEN, "
        f"or run {context.program} auth login --scheme {SCHEME}"
    )


def provider(context: AuthContext) -> dict[str, AccountLogin]:
    """Offer the ``account`` authenticator once an email+password or a login token is set."""
    fields = credentials(context)
    return {SCHEME: AccountLogin(context, fields)} if fields else {}
