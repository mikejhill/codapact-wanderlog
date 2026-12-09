"""Offline tests of the hand-written handlers (envelope hook, account sign-in)."""

from __future__ import annotations

import json
from types import SimpleNamespace

import pytest
from codapact.runtime import HttpRequest, HttpResponse
from codapact.runtime.errors import ApiError, AuthError
from codapact.runtime.oauth import MemoryTokenStore

from codapact_wanderlog import _account as account
from codapact_wanderlog import _envelope as envelope

GET_USER = SimpleNamespace(name="get_current_user", bindings=(SimpleNamespace(method="GET", path="/api/user"),))
LIST_TRIPS = SimpleNamespace(name="list", bindings=(SimpleNamespace(method="GET", path="/api/tripPlans"),))


def test_success_passes_through() -> None:
    result = {"success": True, "data": [1]}
    assert envelope.check(LIST_TRIPS, result) is result


def test_non_dict_passes_through() -> None:
    assert envelope.check(LIST_TRIPS, "ID,Date\n") == "ID,Date\n"


def test_not_logged_in_is_auth_error() -> None:
    body = {"success": False, "messages": ["You must be logged in"], "errTypes": ["notLoggedIn"]}
    with pytest.raises(AuthError, match="You must be logged in"):
        envelope.check(LIST_TRIPS, body)


def test_other_failure_is_api_error() -> None:
    body = {"success": False, "messages": ["Not found"], "errTypes": ["tripPlanNotFound"]}
    with pytest.raises(ApiError) as caught:
        envelope.check(LIST_TRIPS, body)
    assert caught.value.error == "tripPlanNotFound"
    assert "tripPlanNotFound: Not found" in str(caught.value)


def test_anonymous_current_user_is_auth_error() -> None:
    with pytest.raises(AuthError, match="not signed in"):
        envelope.check(GET_USER, {"success": True, "user": None})
    assert envelope.check(GET_USER, {"success": True, "user": {"id": 1}})["user"] == {"id": 1}


class FakeHttp:
    def __init__(self, responses: list[HttpResponse]) -> None:
        self.responses = responses
        self.sent: list[HttpRequest] = []

    def send(self, request: HttpRequest) -> HttpResponse:
        self.sent.append(request)
        return self.responses.pop(0)


def _context(fields: dict[str, str], http: FakeHttp) -> SimpleNamespace:
    store = MemoryTokenStore()
    return SimpleNamespace(
        program="codapact-wanderlog",
        env_prefix="WANDERLOG",
        store=store,
        http=http,
        fields=lambda scheme, required=True: dict(fields),
        session_key=lambda scheme: f"{scheme}.session",
    )


def _ok(cookie: str = "s%3Aabc") -> HttpResponse:
    return HttpResponse(
        200,
        {"Set-Cookie": f"connect.sid={cookie}; Path=/; HttpOnly; Secure"},
        json.dumps({"success": True, "user": {"id": 1}}).encode(),
    )


def test_provider_needs_credentials() -> None:
    assert account.provider(_context({}, FakeHttp([]))) == {}
    assert account.provider(_context({"email": "a@example.com"}, FakeHttp([]))) == {}
    assert "account" in account.provider(_context({"login_token": "t" * 32}, FakeHttp([])))


def test_password_login_sets_cookie_and_caches() -> None:
    http = FakeHttp([_ok()])
    context = _context({"email": "a@example.com", "password": "pw"}, http)
    auth = account.provider(context)["account"]
    request = HttpRequest("GET", "https://wanderlog.com/api/tripPlans", {"Accept": "application/json"})
    signed = auth.authenticate(request, None)
    assert signed.headers["Cookie"] == "connect.sid=s%3Aabc"
    login = http.sent[0]
    assert login.url == "https://wanderlog.com/api/user/login"
    assert json.loads(login.body)["platform"] == "web"
    auth.authenticate(request, None)  # cached: no second login
    assert len(http.sent) == 1


def test_login_token_exchange() -> None:
    http = FakeHttp([_ok("tok")])
    auth = account.provider(_context({"login_token": "T" * 32}, http))["account"]
    auth.authenticate(HttpRequest("GET", "https://wanderlog.com/api/user"), None)
    assert http.sent[0].url.endswith("/api/user/loginToken/login")
    assert json.loads(http.sent[0].body) == {"loginToken": "T" * 32}


def test_refused_login_is_auth_error() -> None:
    refused = HttpResponse(200, {}, json.dumps({"success": False, "messages": ["Wrong password"]}).encode())
    auth = account.provider(_context({"email": "a@example.com", "password": "x"}, FakeHttp([refused])))["account"]
    with pytest.raises(AuthError, match="Wrong password"):
        auth.authenticate(HttpRequest("GET", "https://wanderlog.com/api/user"), None)


def test_expired_and_refresh() -> None:
    http = FakeHttp([_ok("one"), _ok("two")])
    auth = account.provider(_context({"login_token": "T" * 32}, http))["account"]
    request = HttpRequest("GET", "https://wanderlog.com/api/tripPlans")
    assert auth.authenticate(request, None).headers["Cookie"] == "connect.sid=one"
    rejected = HttpResponse(200, {}, b'{"success":false,"errTypes":["notLoggedIn"],"messages":["x"]}')
    assert auth.expired(rejected, None)
    assert not auth.expired(HttpResponse(200, {}, b'{"success":true}'), None)
    assert auth.refresh(None)
    assert auth.authenticate(request, None).headers["Cookie"] == "connect.sid=two"
