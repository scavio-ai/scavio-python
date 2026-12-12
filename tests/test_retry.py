"""Retry / backoff behavior for both transports."""

from __future__ import annotations

from typing import Any

import httpx
import pytest
import requests

import scavio._http as http
from scavio import (
    AsyncScavioClient,
    BadRequestError,
    RateLimitError,
    ScavioAPIError,
    ScavioClient,
    ScavioConnectionError,
    ScavioTimeoutError,
)
from scavio._http import async_request, sync_request
from scavio._ratelimit import AsyncRateLimiter, SyncRateLimiter
from scavio._retry import RetryConfig
from scavio._spec import ENDPOINTS


class FakeResp:
    def __init__(self, status: int, body: Any = None, headers: dict | None = None):
        self.status_code = status
        self._body = body if body is not None else {}
        self.headers = headers or {}

    def json(self) -> Any:
        return self._body


def _run_sync(monkeypatch, responses, *, max_retries=2):
    calls = {"n": 0}
    seq = iter(responses)

    def transport(url, **_):
        calls["n"] += 1
        item = next(seq)
        if isinstance(item, Exception):
            raise item
        return item

    monkeypatch.setattr(http.requests, "post", transport)
    monkeypatch.setattr(http.time, "sleep", lambda _s: None)
    result = sync_request(
        "POST",
        "/x",
        api_key="k",
        base_url="https://api.scavio.dev",
        timeout=1.0,
        rate_limiter=SyncRateLimiter(1000),
        retry=RetryConfig(max_retries=max_retries, base_delay=0.0),
    )
    return result, calls


def test_retries_5xx_then_succeeds(monkeypatch):
    result, calls = _run_sync(
        monkeypatch, [FakeResp(503), FakeResp(502), FakeResp(200, {"ok": 1})]
    )
    assert result == {"ok": 1}
    assert calls["n"] == 3


def test_retry_exhausted_raises_rate_limit(monkeypatch):
    with pytest.raises(RateLimitError):
        _run_sync(monkeypatch, [FakeResp(429), FakeResp(429), FakeResp(429)])


def test_no_retry_on_400(monkeypatch):
    with pytest.raises(BadRequestError):
        _, calls = _run_sync(monkeypatch, [FakeResp(400, {"error": "bad"})])


def test_retries_disabled(monkeypatch):
    with pytest.raises(ScavioAPIError):
        _run_sync(monkeypatch, [FakeResp(503)], max_retries=0)


def test_timeout_retried_then_success(monkeypatch):
    result, calls = _run_sync(
        monkeypatch, [requests.Timeout(), FakeResp(200, {"ok": 1})], max_retries=1
    )
    assert result == {"ok": 1}
    assert calls["n"] == 2


def test_timeout_exhausted_wrapped(monkeypatch):
    with pytest.raises(ScavioTimeoutError):
        _run_sync(monkeypatch, [requests.Timeout()], max_retries=0)


def test_connection_error_exhausted_wrapped(monkeypatch):
    with pytest.raises(ScavioConnectionError):
        _run_sync(
            monkeypatch,
            [requests.ConnectionError(), requests.ConnectionError()],
            max_retries=1,
        )


def test_retry_after_header_honored(monkeypatch):
    slept: list[float] = []
    seq = iter([FakeResp(429, headers={"Retry-After": "0"}), FakeResp(200, {"ok": 1})])

    def transport(url, **_):
        item = next(seq)
        if isinstance(item, Exception):
            raise item
        return item

    monkeypatch.setattr(http.requests, "post", transport)
    monkeypatch.setattr(http.time, "sleep", lambda s: slept.append(s))
    result = sync_request(
        "POST",
        "/x",
        api_key="k",
        base_url="https://api.scavio.dev",
        timeout=1.0,
        rate_limiter=SyncRateLimiter(1000),
        retry=RetryConfig(max_retries=1),
    )
    assert result == {"ok": 1}
    assert slept == [0.0]


# ------------------------------- async --------------------------------------


class FakeAsyncClient:
    def __init__(self, responses):
        self._seq = iter(responses)
        self.calls = 0

    async def post(self, url, **_):
        self.calls += 1
        item = next(self._seq)
        if isinstance(item, Exception):
            raise item
        return item

    async def get(self, url, **_):
        return await self.post(url)


async def _run_async(monkeypatch, responses, *, max_retries=2):
    async def no_sleep(_s):
        return None

    monkeypatch.setattr(http.asyncio, "sleep", no_sleep)
    fake = FakeAsyncClient(responses)
    result = await async_request(
        "POST",
        "/x",
        api_key="k",
        base_url="https://api.scavio.dev",
        timeout=1.0,
        http_client=fake,
        rate_limiter=AsyncRateLimiter(1000),
        retry=RetryConfig(max_retries=max_retries, base_delay=0.0),
    )
    return result, fake


async def test_async_retries_then_succeeds(monkeypatch):
    result, fake = await _run_async(
        monkeypatch, [FakeResp(503), FakeResp(200, {"ok": 1})]
    )
    assert result == {"ok": 1}
    assert fake.calls == 2


async def test_async_network_error_wrapped(monkeypatch):
    with pytest.raises(ScavioConnectionError):
        await _run_async(
            monkeypatch,
            [httpx.ConnectError("boom"), httpx.ConnectError("boom")],
            max_retries=1,
        )


async def test_async_timeout_wrapped(monkeypatch):
    with pytest.raises(ScavioTimeoutError):
        await _run_async(monkeypatch, [httpx.ReadTimeout("slow")], max_retries=0)


# ------------------------- per-endpoint no_retry ----------------------------


def test_only_the_try_later_stores_opt_out_of_a_retry():
    assert {ep.namespace for ep in ENDPOINTS.values() if ep.no_retry} == {
        "supreme",
        "pokemoncenter",
        "playstationdirect",
    }


SUPREME_CALLS = [
    ("supreme", "catalog", {}),
    ("supreme", "product", {"handle": "zwliej0szfmljotq"}),
    ("supreme", "stores", {}),
    ("pokemoncenter", "search", {"query": "pikachu"}),
    ("pokemoncenter", "category", {"slug": "plush"}),
    ("pokemoncenter", "categories", {}),
    ("pokemoncenter", "product", {"id": "72-10815-101"}),
    ("playstationdirect", "search", {"query": "dualsense"}),
    ("playstationdirect", "search", {}),
    ("playstationdirect", "product", {"ids": ["1000039935", "1000035016"]}),
]


@pytest.mark.parametrize(("namespace", "method", "kwargs"), SUPREME_CALLS)
@pytest.mark.parametrize(("statuses", "calls"), [([503], 1), ([502, 503], 2)])
async def test_try_later_503_is_raised_at_once(
    monkeypatch, namespace, method, kwargs, statuses, calls
):
    """"Try again later" is never repeated, not even after a retried 502; sync and async."""
    later = {"error": "Please try again later."}

    def answers():
        tail = [FakeResp(200, {"ok": 1})] * 3
        return [FakeResp(s, later, {"Retry-After": "900"}) for s in statuses] + tail

    async def no_sleep(_s):
        return None

    fake = FakeAsyncClient(answers())
    seq, sent = iter(answers()), []

    def transport(url, **_):
        sent.append(url)
        return next(seq)

    monkeypatch.setattr(http.requests, "post", transport)
    monkeypatch.setattr(http.time, "sleep", lambda _s: None)
    monkeypatch.setattr(http.asyncio, "sleep", no_sleep)
    with pytest.raises(ScavioAPIError) as err:
        getattr(getattr(ScavioClient(api_key="k", max_retries=5), namespace), method)(**kwargs)
    assert err.value.status_code == 503
    assert len(sent) == calls

    client = AsyncScavioClient(api_key="k", max_retries=5)
    monkeypatch.setattr(client, "_ensure_client", lambda: fake)
    with pytest.raises(ScavioAPIError) as err:
        await getattr(getattr(client, namespace), method)(**kwargs)
    assert err.value.status_code == 503
    assert fake.calls == calls


def test_other_namespaces_still_retry_a_503(monkeypatch):
    seq = iter([FakeResp(503), FakeResp(200, {"ok": 1})])
    monkeypatch.setattr(http.requests, "post", lambda url, **_: next(seq))
    monkeypatch.setattr(http.time, "sleep", lambda _s: None)
    assert ScavioClient(api_key="k").louisvuitton.stores() == {"ok": 1}
