"""``client.batch``: the Batch API, any data endpoint as one background job.

    batch = client.batch.create(requests=[...], matrix={...})
    client.batch.wait(batch["data"]["id"])          # poll until it finishes
    for item in client.batch.results(batch["data"]["id"]):
        ...                                         # one dict per item, streamed
    client.batch.get(batch_id, cursor=..., limit=100)
    client.batch.cancel(batch_id)
    client.batch.list()

Each item is billed exactly like the single call to its endpoint when it runs;
failed and skipped items, creating, polling, downloading and cancelling are
free. Results are kept 7 days. Hand-written (not generated) for the same reasons
as ``_extract.py``: path parameters, query strings, DELETE, an
``Idempotency-Key`` header, and a streamed JSON-lines download.
"""

from __future__ import annotations

import asyncio
import json as _json
import time
import uuid
from typing import TYPE_CHECKING, Any, AsyncIterator, Iterator, Literal, Optional

import httpx
import requests

from ._exceptions import (
    ScavioConnectionError,
    ScavioError,
    ScavioJobTimeoutError,
    ScavioTimeoutError,
)
from ._http import _build_headers, _handle_error, _safe_json

if TYPE_CHECKING:
    from ._async_client import AsyncScavioClient
    from ._client import ScavioClient

ItemStatus = Literal["queued", "running", "succeeded", "failed", "skipped"]

BATCH_PATH = "/api/v1/batch"
TERMINAL_STATUSES = frozenset({"completed", "failed", "cancelled"})
# A results download can run for minutes on a 10,000-item batch: 10 s to
# connect, then up to 5 minutes between chunks.
_STREAM_TIMEOUT = (10.0, 300.0)


def _batch_path(batch_id: str, suffix: str = "") -> str:
    if not batch_id or not isinstance(batch_id, str):
        raise ScavioError("batch id must be a non-empty string")
    return f"{BATCH_PATH}/{batch_id}{suffix}"


def _create_body(
    requests_: Optional[list[dict[str, Any]]],
    matrix: Optional[dict[str, Any]],
    webhook_url: Optional[str],
    max_concurrency: Optional[int],
    extra: dict[str, Any],
) -> dict[str, Any]:
    if not requests_ and not matrix:
        raise ScavioError("a batch needs requests, a matrix, or both")
    body: dict[str, Any] = {}
    if requests_:
        body["requests"] = list(requests_)
    if matrix:
        body["matrix"] = matrix
    if webhook_url is not None:
        body["webhook_url"] = webhook_url
    if max_concurrency is not None:
        body["max_concurrency"] = max_concurrency
    body.update(extra)
    return body


def _status_query(
    cursor: Optional[str],
    limit: Optional[int],
    status: Optional[str],
    include_response: Optional[bool],
) -> dict[str, str]:
    query: dict[str, str] = {}
    if cursor is not None:
        query["cursor"] = str(cursor)
    if limit is not None:
        query["limit"] = str(limit)
    if status is not None:
        query["status"] = status
    if include_response is not None:
        query["include_response"] = "true" if include_response else "false"
    return query


def _idempotency_header(key: Optional[str]) -> dict[str, str]:
    # Always sent, so the SDK's automatic retry of a timed-out POST returns the
    # batch the first attempt created instead of starting a second one.
    return {"Idempotency-Key": key if key is not None else str(uuid.uuid4())}


def _finished(page: dict[str, Any]) -> bool:
    """Terminal, and no item still settling (a cancel lets running items finish)."""
    data = page.get("data") or {}
    return (
        data.get("status") in TERMINAL_STATUSES
        and not data.get("queued")
        and not data.get("running")
    )


def _stream_headers(api_key: str) -> dict[str, str]:
    headers = _build_headers(api_key)
    headers["Accept"] = "application/x-ndjson"
    return headers


class BatchNamespace:
    """``client.batch``: create, poll, download, cancel and list batch jobs."""

    def __init__(self, client: "ScavioClient") -> None:
        self._client = client

    def create(
        self,
        requests: Optional[list[dict[str, Any]]] = None,
        *,
        matrix: Optional[dict[str, Any]] = None,
        webhook_url: Optional[str] = None,
        max_concurrency: Optional[int] = None,
        idempotency_key: Optional[str] = None,
        **extra: Any,
    ) -> dict[str, Any]:
        """Start a batch: many calls to any data endpoint as one background job.

        Returns 202's body at once: ``{"data": {"id", "object", "status",
        "items", "duplicates_removed", "estimated_credits", "status_url",
        "results_url", "webhook_secret"?}, "credits_used": 0}``.

        Args:
            requests: Items, each ``{"endpoint": "/api/v1/walmart/product",
                "body": {...}, "ref": "your-id"}``. ``endpoint`` is the path you
                would call; ``body`` the JSON you would POST to it.
            matrix: ``{"endpoint", "body", "expand": {field: [values]}}``: one
                item per combination of the expand values (the cross product),
                each with the shared ``body``. Send requests, a matrix, or both.
            webhook_url: Public https URL for one signed event when the batch
                completes, fails or is cancelled (see ``scavio.verify_webhook``).
            max_concurrency: Run at most this many items at once (1-50).
                Default: your plan's concurrency minus one.
            idempotency_key: Repeating a create with the same key within 24 hours
                returns the original batch. Generated per call when omitted.

        Each item is billed at its own endpoint's price when it runs; failed
        and skipped items are free. Plan item caps: Free 25, PAYG 2,000, Hobby
        1,000, Project 2,000, Bootstrap 5,000, Startup and above 10,000.
        """
        return self._client._send(
            "POST",
            BATCH_PATH,
            json=_create_body(requests, matrix, webhook_url, max_concurrency, extra),
            headers=_idempotency_header(idempotency_key),
        )

    def get(
        self,
        batch_id: str,
        *,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
        status: Optional[ItemStatus] = None,
        include_response: Optional[bool] = None,
    ) -> dict[str, Any]:
        """A batch's live progress and one page of its items, in input order. Free.

        Returns ``{"data": {"id", "status", "stopped_reason", "items",
        "succeeded", "failed", "skipped", "queued", "running", "credits_used",
        ..., "results": [{"index", "ref", "endpoint", "body", "status",
        "http_status", "credits_used", "error", "duration_ms", "response"}],
        "next_cursor"}}``. ``next_cursor`` is None on the last page.

        Args:
            cursor: ``next_cursor`` from the previous response.
            limit: Items per response, 1-100 (server default 25).
            status: Only items with this status.
            include_response: False pages through items without their responses.
        """
        return self._client._send(
            "GET",
            _batch_path(batch_id),
            params=_status_query(cursor, limit, status, include_response),
        )

    def wait(
        self,
        batch_id: str,
        *,
        poll_interval: float = 5.0,
        timeout: Optional[float] = None,
    ) -> dict[str, Any]:
        """Poll until the batch has finished and no item is still running.

        Returns the final status (summary only, no items); read the items with
        :meth:`results` or :meth:`get`. Raises :class:`ScavioJobTimeoutError`
        (``job_id``, ``last_status``) if ``timeout`` seconds pass first; the
        batch keeps running.
        """
        deadline = None if timeout is None else time.monotonic() + timeout
        while True:
            last = self.get(batch_id, limit=1, include_response=False)
            if _finished(last):
                data = dict(last.get("data") or {})
                data.pop("results", None)
                data.pop("next_cursor", None)
                return {"data": data}
            if deadline is not None and time.monotonic() + poll_interval > deadline:
                raise ScavioJobTimeoutError(batch_id, "batch", last)
            time.sleep(poll_interval)

    def results(
        self, batch_id: str, *, status: Optional[ItemStatus] = None
    ) -> Iterator[dict[str, Any]]:
        """Every item of the batch, streamed one dict per item in input order. Free.

        Reads the JSON-lines download line by line, so memory stays flat on a
        10,000-item batch. Works while the batch runs (items so far).
        """
        c = self._client
        c._rate_limiter.wait()
        try:
            resp = requests.get(
                f"{c._base_url}{_batch_path(batch_id, '/results')}",
                headers=_stream_headers(c._api_key),
                params={"status": status} if status else None,
                timeout=_STREAM_TIMEOUT,
                stream=True,
            )
        except requests.Timeout as exc:
            raise ScavioTimeoutError(str(exc)) from exc
        except requests.RequestException as exc:
            raise ScavioConnectionError(str(exc)) from exc
        with resp:
            if not 200 <= resp.status_code < 300:
                _handle_error(resp.status_code, _safe_json(resp))
            for line in resp.iter_lines():
                if line:
                    yield _json.loads(line)

    def cancel(self, batch_id: str) -> dict[str, Any]:
        """Stop a queued or running batch. Free.

        Items not started are skipped and never billed; running items finish.
        Raises a 409 :class:`ScavioAPIError` if the batch has already finished.
        """
        return self._client._send("DELETE", _batch_path(batch_id))

    def list(self) -> dict[str, Any]:
        """Your 50 most recent batches, newest first, without their items. Free."""
        return self._client._send("GET", BATCH_PATH)


class AsyncBatchNamespace:
    """``client.batch`` on the async client: same surface, every call awaitable."""

    def __init__(self, client: "AsyncScavioClient") -> None:
        self._client = client

    async def create(
        self,
        requests: Optional[list[dict[str, Any]]] = None,
        *,
        matrix: Optional[dict[str, Any]] = None,
        webhook_url: Optional[str] = None,
        max_concurrency: Optional[int] = None,
        idempotency_key: Optional[str] = None,
        **extra: Any,
    ) -> dict[str, Any]:
        """Start a batch. Same arguments and response as :meth:`BatchNamespace.create`."""
        return await self._client._send(
            "POST",
            BATCH_PATH,
            json=_create_body(requests, matrix, webhook_url, max_concurrency, extra),
            headers=_idempotency_header(idempotency_key),
        )

    async def get(
        self,
        batch_id: str,
        *,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
        status: Optional[ItemStatus] = None,
        include_response: Optional[bool] = None,
    ) -> dict[str, Any]:
        """A batch's progress and one page of items. Same as :meth:`BatchNamespace.get`."""
        return await self._client._send(
            "GET",
            _batch_path(batch_id),
            params=_status_query(cursor, limit, status, include_response),
        )

    async def wait(
        self,
        batch_id: str,
        *,
        poll_interval: float = 5.0,
        timeout: Optional[float] = None,
    ) -> dict[str, Any]:
        """Poll until finished. Same as :meth:`BatchNamespace.wait`."""
        deadline = None if timeout is None else time.monotonic() + timeout
        while True:
            last = await self.get(batch_id, limit=1, include_response=False)
            if _finished(last):
                data = dict(last.get("data") or {})
                data.pop("results", None)
                data.pop("next_cursor", None)
                return {"data": data}
            if deadline is not None and time.monotonic() + poll_interval > deadline:
                raise ScavioJobTimeoutError(batch_id, "batch", last)
            await asyncio.sleep(poll_interval)

    async def results(
        self, batch_id: str, *, status: Optional[ItemStatus] = None
    ) -> AsyncIterator[dict[str, Any]]:
        """Every item, streamed. Same as :meth:`BatchNamespace.results`."""
        c = self._client
        await c._rate_limiter.wait()
        http = c._ensure_client()
        try:
            async with http.stream(
                "GET",
                f"{c._base_url}{_batch_path(batch_id, '/results')}",
                headers=_stream_headers(c._api_key),
                params={"status": status} if status else None,
                timeout=httpx.Timeout(_STREAM_TIMEOUT[1], connect=_STREAM_TIMEOUT[0]),
            ) as resp:
                if not 200 <= resp.status_code < 300:
                    await resp.aread()
                    _handle_error(resp.status_code, _safe_json(resp))
                async for line in resp.aiter_lines():
                    if line:
                        yield _json.loads(line)
        except httpx.TimeoutException as exc:
            raise ScavioTimeoutError(str(exc)) from exc
        except httpx.TransportError as exc:
            raise ScavioConnectionError(str(exc)) from exc

    async def cancel(self, batch_id: str) -> dict[str, Any]:
        """Stop a batch. Same as :meth:`BatchNamespace.cancel`."""
        return await self._client._send("DELETE", _batch_path(batch_id))

    async def list(self) -> dict[str, Any]:
        """Your 50 most recent batches. Same as :meth:`BatchNamespace.list`."""
        return await self._client._send("GET", BATCH_PATH)
