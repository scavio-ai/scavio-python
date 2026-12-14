"""client.batch: wire mapping, the wait helper, and the streamed results download."""

from __future__ import annotations

import asyncio
import inspect
import json as jsonlib
from typing import Any

import httpx
import pytest

from scavio import AsyncScavioClient, ScavioClient, ScavioError, ScavioJobTimeoutError
from scavio._batch import AsyncBatchNamespace, BatchNamespace
from scavio._exceptions import NotFoundError, RateLimitError

BID = "bat_01a275f1-0e7a-7000-b7b8-5ec62bf7fb96"


def _patch_sync(monkeypatch, responses=None):
    calls: list[dict[str, Any]] = []
    queue = list(responses or [])

    def fake(method, path, *, json=None, params=None, extra_headers=None, **_):
        calls.append(
            dict(method=method, path=path, json=json, params=params, headers=extra_headers)
        )
        return queue.pop(0) if queue else {"data": {"id": BID, "status": "queued"}}

    monkeypatch.setattr("scavio._client.sync_request", fake)
    return calls


def _patch_async(monkeypatch, responses=None):
    calls: list[dict[str, Any]] = []
    queue = list(responses or [])

    async def fake(method, path, *, json=None, params=None, extra_headers=None, **_):
        calls.append(
            dict(method=method, path=path, json=json, params=params, headers=extra_headers)
        )
        return queue.pop(0) if queue else {"data": {"id": BID, "status": "queued"}}

    monkeypatch.setattr("scavio._async_client.async_request", fake)
    return calls


REQUESTS = [
    {"endpoint": "/api/v1/walmart/product", "body": {"product_id": "13544111159"}, "ref": "sku-1"}
]
MATRIX = {
    "endpoint": "/api/v1/walmart/product",
    "body": {"delivery_zip": "72712"},
    "expand": {"product_id": ["13544111159", "15714556693"], "store_id": ["100", "5260"]},
}


def test_create_wire(monkeypatch):
    calls = _patch_sync(monkeypatch)
    ScavioClient(api_key="sk_test").batch.create(
        REQUESTS,
        matrix=MATRIX,
        webhook_url="https://example.com/h",
        max_concurrency=3,
        idempotency_key="k1",
    )
    (c,) = calls
    assert (c["method"], c["path"]) == ("POST", "/api/v1/batch")
    assert c["json"] == {
        "requests": REQUESTS,
        "matrix": MATRIX,
        "webhook_url": "https://example.com/h",
        "max_concurrency": 3,
    }
    assert c["headers"] == {"Idempotency-Key": "k1"}


def test_create_drops_unset_and_generates_a_key_per_call(monkeypatch):
    calls = _patch_sync(monkeypatch)
    b = ScavioClient(api_key="sk_test").batch
    b.create(matrix=MATRIX)
    b.create(matrix=MATRIX)
    assert calls[0]["json"] == {"matrix": MATRIX}
    k1, k2 = calls[0]["headers"]["Idempotency-Key"], calls[1]["headers"]["Idempotency-Key"]
    assert k1 and k2 and k1 != k2


def test_create_needs_requests_or_matrix(monkeypatch):
    _patch_sync(monkeypatch)
    with pytest.raises(ScavioError):
        ScavioClient(api_key="sk_test").batch.create()


def test_get_cancel_list_wire(monkeypatch):
    calls = _patch_sync(monkeypatch)
    b = ScavioClient(api_key="sk_test").batch
    b.get(BID, cursor="24", limit=100, status="failed", include_response=False)
    b.get(BID)
    b.cancel(BID)
    b.list()
    assert [(c["method"], c["path"]) for c in calls] == [
        ("GET", f"/api/v1/batch/{BID}"),
        ("GET", f"/api/v1/batch/{BID}"),
        ("DELETE", f"/api/v1/batch/{BID}"),
        ("GET", "/api/v1/batch"),
    ]
    assert calls[0]["params"] == {
        "cursor": "24",
        "limit": "100",
        "status": "failed",
        "include_response": "false",
    }
    assert calls[1]["params"] == {}


def test_empty_batch_id_rejected(monkeypatch):
    _patch_sync(monkeypatch)
    with pytest.raises(ScavioError):
        ScavioClient(api_key="sk_test").batch.get("")


def _st(status: str, queued: int = 0, running: int = 0) -> dict[str, Any]:
    return {
        "data": {
            "id": BID,
            "status": status,
            "queued": queued,
            "running": running,
            "results": [],
            "next_cursor": None,
        }
    }


def test_wait_polls_until_finished_and_nothing_still_running(monkeypatch):
    monkeypatch.setattr("scavio._batch.time.sleep", lambda s: None)
    # A cancelled batch with items still running is not done yet.
    calls = _patch_sync(
        monkeypatch, [_st("running", 3, 2), _st("cancelled", 0, 2), _st("cancelled")]
    )
    out = ScavioClient(api_key="sk_test").batch.wait(BID, poll_interval=0.01)
    assert len(calls) == 3
    assert calls[0]["params"] == {"limit": "1", "include_response": "false"}
    assert out == {"data": {"id": BID, "status": "cancelled", "queued": 0, "running": 0}}


def test_wait_timeout_raises_with_the_id(monkeypatch):
    monkeypatch.setattr("scavio._batch.time.sleep", lambda s: None)
    _patch_sync(monkeypatch, [_st("running", 5, 1)] * 50)
    with pytest.raises(ScavioJobTimeoutError) as e:
        ScavioClient(api_key="sk_test").batch.wait(BID, poll_interval=10, timeout=5)
    assert e.value.job_id == BID and e.value.job_type == "batch"


class _StreamResp:
    def __init__(self, status: int, lines: list[bytes], body: Any = None):
        self.status_code = status
        self._lines = lines
        self._body = body

    def iter_lines(self):
        yield from self._lines

    def json(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


LINES = [
    jsonlib.dumps(
        {
            "index": 0,
            "ref": "sku-1",
            "status": "succeeded",
            "response": {"data": {"id": "13544111159"}},
        }
    ).encode(),
    b"",
    jsonlib.dumps(
        {"index": 1, "ref": None, "status": "failed", "response": {"error": "x"}}
    ).encode(),
]


def test_results_streams_lines(monkeypatch):
    seen: dict[str, Any] = {}

    def fake_get(url, headers=None, params=None, timeout=None, stream=False):
        seen.update(url=url, headers=headers, params=params, timeout=timeout, stream=stream)
        return _StreamResp(200, LINES)

    monkeypatch.setattr("scavio._batch.requests.get", fake_get)
    items = list(ScavioClient(api_key="sk_test").batch.results(BID, status="succeeded"))
    assert [i["index"] for i in items] == [0, 1]
    assert seen["url"] == f"https://api.scavio.dev/api/v1/batch/{BID}/results"
    assert seen["params"] == {"status": "succeeded"} and seen["stream"] is True
    assert seen["headers"]["Authorization"] == "Bearer sk_test"
    assert seen["headers"]["Accept"] == "application/x-ndjson"


@pytest.mark.parametrize("status,exc", [(404, NotFoundError), (429, RateLimitError)])
def test_results_maps_errors(monkeypatch, status, exc):
    monkeypatch.setattr(
        "scavio._batch.requests.get",
        lambda *a, **k: _StreamResp(status, [], {"error": "nope"}),
    )
    with pytest.raises(exc):
        list(ScavioClient(api_key="sk_test").batch.results(BID))


def test_async_wire_and_results(monkeypatch):
    calls = _patch_async(monkeypatch, [{"data": {"id": BID}}, _st("completed"), {"data": []}])
    seen: dict[str, Any] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["url"] = str(request.url)
        return httpx.Response(200, content=b"\n".join(LINES) + b"\n")

    async def run():
        client = AsyncScavioClient(api_key="sk_test")
        client._http_client = httpx.AsyncClient(transport=httpx.MockTransport(handler))
        await client.batch.create(REQUESTS, idempotency_key="k")
        await client.batch.wait(BID, poll_interval=0)
        await client.batch.list()
        return [i async for i in client.batch.results(BID)]

    items = asyncio.run(run())
    assert [(c["method"], c["path"]) for c in calls] == [
        ("POST", "/api/v1/batch"),
        ("GET", f"/api/v1/batch/{BID}"),
        ("GET", "/api/v1/batch"),
    ]
    assert [i["index"] for i in items] == [0, 1]
    assert seen["url"] == f"https://api.scavio.dev/api/v1/batch/{BID}/results"


def test_async_results_maps_errors():
    async def run():
        client = AsyncScavioClient(api_key="sk_test")
        client._http_client = httpx.AsyncClient(
            transport=httpx.MockTransport(
                lambda r: httpx.Response(404, json={"error": "Batch not found."})
            )
        )
        return [i async for i in client.batch.results(BID)]

    with pytest.raises(NotFoundError):
        asyncio.run(run())


@pytest.mark.parametrize("method", ["create", "get", "wait", "results", "cancel", "list"])
def test_sync_and_async_signatures_match(method):
    s = inspect.signature(getattr(BatchNamespace, method))
    a = inspect.signature(getattr(AsyncBatchNamespace, method))
    assert list(s.parameters) == list(a.parameters)
