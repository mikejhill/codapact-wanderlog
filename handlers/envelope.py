"""Turn Wanderlog's ``success: false`` answers into CLI errors.

Wanderlog answers every API call with HTTP 200. A failure is a body like
``{"success": false, "errTypes": ["notLoggedIn"], "messages": ["You must be logged in"]}``.
This hook raises instead of printing that body as a result:

* ``notLoggedIn`` (and ``getCurrentUser`` answering ``user: null``) is an auth error
  (exit 3), so `doctor` and scripts see a missing or expired session.
* Any other ``errTypes`` is an API error (exit 1) whose message names the error type.
"""

from __future__ import annotations

import json
from typing import Any

from codapact.runtime.errors import ApiError, AuthError

AUTH_ERRORS = frozenset({"notLoggedIn", "notAuthorized", "loginRequired"})
SIGN_IN = "not signed in to Wanderlog (or the session expired): run codapact-wanderlog auth login"


def check(operation: Any, result: Any) -> Any:
    """Return ``result`` unchanged, or raise for a failure envelope.

    Results arrive decoded to model names (``errTypes`` is ``err_types``); text results
    (CSV) are checked for a JSON failure body too, since Wanderlog sends those as 200.
    """
    if isinstance(result, str):
        failure = _text_failure(result)
        if failure is not None:
            check(operation, failure)
        return result
    if not isinstance(result, dict):
        return result
    name = getattr(operation, "name", str(operation))
    if result.get("success") is False:
        types = [str(t) for t in result.get("err_types") or result.get("errTypes") or []]
        messages = [str(m) for m in result.get("messages") or []]
        message = "; ".join(messages) or str(result.get("error") or "request failed")
        if AUTH_ERRORS.intersection(types):
            raise AuthError(f"{message}: {SIGN_IN.split(': ', 1)[1]}")
        error = types[0] if types else "unexpectedError"
        failure = ApiError(name, 200, error, result)
        failure.args = (f"{name} failed: {error}: {message}",)
        raise failure
    if _is_current_user(operation) and "user" in result and result["user"] is None:
        raise AuthError(SIGN_IN)
    return result


def _text_failure(text: str) -> dict[str, Any] | None:
    stripped = text.lstrip()
    if not stripped.startswith("{"):
        return None
    try:
        data = json.loads(stripped)
    except ValueError:
        return None
    return data if isinstance(data, dict) and data.get("success") is False else None


def _is_current_user(operation: Any) -> bool:
    for binding in getattr(operation, "bindings", ()):
        if getattr(binding, "method", "").upper() == "GET" and getattr(binding, "path", None) == "/api/user":
            return True
    return False


class EnvelopeHook:
    """Call hook: raises on ``success: false`` after the response is decoded."""

    def before(self, operation: Any, arguments: Any) -> Any:
        return arguments

    def after(self, operation: Any, result: Any) -> Any:
        return check(operation, result)


class Extension:
    """CLI extension that installs the hook on every command."""

    def __init__(self, runtime: Any) -> None:
        self.runtime = runtime

    def hooks(self, args: Any) -> list[EnvelopeHook]:
        return [EnvelopeHook()]

    def notes(self) -> list[str]:
        return [
            "Wanderlog answers HTTP 200 even on failure; the CLI turns `success: false` into "
            "exit 1 (exit 3 for notLoggedIn) with the server's errTypes in the message.",
            "A trip `key` (16 characters, from `trips list`) grants access by itself: treat it "
            "like a password; `--verbose` traces show it in URLs. Trip edits go through "
            "`edit apply-ops` (json0 ops); run `trips get KEY` first so list positions are "
            "current. Result keys are snake_case in --extract paths (`err_types`), except the trip document from `trips get`, which keeps Wanderlog's names (`tripPlan.itinerary.sections`) because apply-ops paths use them. --query indexes lists with [N].",
        ]


def extension(runtime: Any) -> Extension:
    return Extension(runtime)
