"""client.tools: the catalog of every endpoint, search, describe, call and the agent tools."""

from __future__ import annotations

import gzip
import json
import re
from pathlib import Path
from typing import Any

import pytest

import scavio
from scavio import AsyncScavioClient, ScavioClient, ScavioError, tool_catalog
from scavio._spec import ENDPOINTS

CATALOG = json.loads(
    gzip.decompress((Path(scavio.__file__).parent / "_catalog.json.gz").read_bytes())
)
HANDWRITTEN = re.compile(r"^/api/v1/(batch(/.*)?|extract/(crawl|batch)/\{id\})$")


def _patch_sync(monkeypatch, response=None):
    calls: list[dict[str, Any]] = []

    def fake(method, path, *, json=None, params=None, extra_headers=None, **_):
        calls.append(dict(method=method, path=path, json=json, params=params))
        return response or {"data": {"ok": True}}

    monkeypatch.setattr("scavio._client.sync_request", fake)
    return calls


def _patch_async(monkeypatch, response=None):
    calls: list[dict[str, Any]] = []

    async def fake(method, path, *, json=None, params=None, extra_headers=None, **_):
        calls.append(dict(method=method, path=path, json=json, params=params))
        return response or {"data": {"ok": True}}

    monkeypatch.setattr("scavio._async_client.async_request", fake)
    return calls


# --- the catalog ----------------------------------------------------------------


def test_catalog_shape():
    assert CATALOG["count"] == len(CATALOG["tools"]) > 2000
    names = [t["name"] for t in CATALOG["tools"]]
    assert len(names) == len(set(names))
    for tool in CATALOG["tools"]:
        assert tool["method"] in {"GET", "POST", "DELETE"}
        assert tool["path"].startswith("/api/v")
        assert tool["input_schema"]["type"] == "object"
        assert tool["platform"] in CATALOG["platforms"]
        assert re.fullmatch(r"[A-Za-z0-9_-]{1,64}", tool["name"]), tool["name"]


def test_every_catalog_tool_has_a_named_method():
    """A new endpoint must get a typed method too (scripts/sync_catalog.py --emit)."""
    have = {re.sub(r"\{[^}]*\}", "*", ep.path) for ep in ENDPOINTS.values()}
    missing = [
        t["path"]
        for t in CATALOG["tools"]
        if re.sub(r"\{[^}]*\}", "*", t["path"]) not in have and not HANDWRITTEN.match(t["path"])
    ]
    assert missing == []


def test_every_spec_endpoint_is_in_the_catalog_or_retired():
    catalog = {(t["method"], t["path"]) for t in CATALOG["tools"]}
    # Retired on the API (410) or not a catalog tool; kept so old code keeps importing.
    allowed = {
        "/api/v1/amazon/options",
        "/api/v1/youtube/metadata",
        "/api/v1/google/customsearch",
    }
    stray = [
        ep.path
        for ep in ENDPOINTS.values()
        if (ep.http, ep.path) not in catalog
        and ep.path not in allowed
        and not ep.path.startswith("/api/v1/linkedin/")
    ]
    assert stray == []


def test_new_platforms_are_namespaces():
    client = ScavioClient(api_key="sk_test")
    for ns, method in [
        ("douyin", "user_posts"),
        ("weibo", "hot_search"),
        ("etsy", "search"),
        ("facebook", "profile"),
        ("github", "repo"),
        ("pinterest", "pin"),
        ("twitch", "clip"),
        ("ads", "dossier"),
    ]:
        assert callable(getattr(getattr(client, ns), method))
    assert callable(client.tiktok.ads_search)
    assert callable(client.home_depot.clearance)
    assert callable(client.google.maps_geo_grid)


# --- search, list, describe, definitions ----------------------------------------


@pytest.mark.parametrize(
    "query, expected",
    [
        ("walmart product reviews", "walmart_reviews"),
        ("homes for sale in austin zillow", "zillow_search"),
        ("etsy ceramic mug", "etsy_search"),
        ("salaries at amazon", "glassdoor_salaries"),
        ("costco warehouse gas prices", "costco_gas"),
        ("github repo issues", "github_repo_issues"),
        ("screenshot of a website", "extract_screenshot"),
        ("home depot clearance", "homedepot_clearance"),
        ("twitter search posts", "x_search"),
    ],
)
def test_search_ranks_the_right_tool_first_or_close(query, expected):
    names = [hit["name"] for hit in tool_catalog.search(query, limit=3)]
    assert expected in names, names


def test_search_scope_and_errors():
    hits = tool_catalog.search("product reviews", platforms=["walmart"])
    assert hits and all(h["platform"] == "walmart" for h in hits)
    assert "inputs" in hits[0] and "credits" in hits[0]
    with pytest.raises(ScavioError):
        tool_catalog.search("  ")
    with pytest.raises(ScavioError, match="Unknown platform"):
        tool_catalog.search("x", platforms=["not-a-site"])


def test_platform_aliases():
    assert all(h["platform"] == "x" for h in tool_catalog.search("tweets", platforms=["Twitter"]))


def test_list_and_describe():
    etsy = tool_catalog.list("etsy")
    assert {t["name"] for t in etsy} >= {"etsy_search", "etsy_product"}
    full = tool_catalog.describe("etsy_search")
    assert full["path"] == "/api/v1/etsy/search"
    assert full["sdk_method"] == "client.etsy.search"
    assert "query" in full["input_schema"]["properties"]
    with pytest.raises(ScavioError, match="Closest: etsy_search"):
        tool_catalog.describe("etsy_serch")


def test_definitions_formats():
    openai = tool_catalog.definitions(["etsy_search"], format="openai")[0]
    assert openai["type"] == "function" and openai["function"]["name"] == "etsy_search"
    assert openai["function"]["description"].endswith("Costs 2 credits.")
    anthropic = tool_catalog.definitions(platforms=["etsy"], format="anthropic")
    assert {d["name"] for d in anthropic} >= {"etsy_search", "etsy_shop"}
    assert "input_schema" in anthropic[0]
    with pytest.raises(ScavioError):
        tool_catalog.definitions()


# --- call ------------------------------------------------------------------------


def test_call_post_body(monkeypatch):
    calls = _patch_sync(monkeypatch)
    client = ScavioClient(api_key="sk_test")
    client.tools.call("etsy_search", {"query": "mug", "page": 2, "sort": None})
    assert calls == [
        dict(
            method="POST", path="/api/v1/etsy/search", json={"query": "mug", "page": 2}, params=None
        )
    ]


def test_call_path_and_query(monkeypatch):
    calls = _patch_sync(monkeypatch)
    client = ScavioClient(api_key="sk_test")
    client.tools.call("batch_status_get", {"id": "b/1", "limit": 5, "include_response": True})
    client.tools.call("extract_crawl_status_cancel", {"id": "crawl_1"})
    assert calls[0] == dict(
        method="GET",
        path="/api/v1/batch/b%2F1",
        json=None,
        params={"limit": "5", "include_response": "true"},
    )
    assert calls[1]["method"] == "DELETE" and calls[1]["path"] == "/api/v1/extract/crawl/crawl_1"


def test_call_checks_required_inputs_before_any_request(monkeypatch):
    calls = _patch_sync(monkeypatch)
    client = ScavioClient(api_key="sk_test")
    with pytest.raises(ScavioError, match="needs query"):
        client.tools.call("etsy_search", {})
    assert calls == []


async def test_async_call(monkeypatch):
    calls = _patch_async(monkeypatch)
    client = AsyncScavioClient(api_key="sk_test")
    await client.tools.call("douyin_user_posts", {"sec_user_id": "MS4w"})
    assert calls[0]["path"] == "/api/v1/douyin/user/posts"
    assert calls[0]["json"] == {"sec_user_id": "MS4w"}


# --- agent tools -----------------------------------------------------------------


def test_agent_tool_definitions():
    client = ScavioClient(api_key="sk_test")
    names = [d["function"]["name"] for d in client.tools.agent_tools("openai")]
    assert names == ["search_tools", "get_tool_details", "call_tool"]
    spec = client.tools.agent_tools()[0]
    assert str(len(CATALOG["platforms"])) in spec["description"]


def test_run_agent_tool(monkeypatch):
    calls = _patch_sync(monkeypatch, {"data": {"items": []}})
    client = ScavioClient(api_key="sk_test")
    found = client.tools.run_agent_tool("search_tools", {"query": "etsy mug"})
    assert found["tools"][0]["name"] == "etsy_search"
    assert client.tools.run_agent_tool("get_tool_details", {"name": "etsy_search"})["credits"] == 2
    assert "error" in client.tools.run_agent_tool("get_tool_details", {"name": "nope"})
    assert client.tools.run_agent_tool("call_tool", {"name": "etsy_search"})["error"].startswith(
        "etsy_search needs query"
    )
    out = client.tools.run_agent_tool(
        "call_tool", {"name": "etsy_search", "arguments": {"query": "mug"}}
    )
    assert out == {"data": {"items": []}} and len(calls) == 1
    assert "error" in client.tools.run_agent_tool("other", {})


async def test_async_run_agent_tool(monkeypatch):
    _patch_async(monkeypatch, {"data": {"x": 1}})
    client = AsyncScavioClient(api_key="sk_test")
    out = await client.tools.run_agent_tool(
        "call_tool", {"name": "etsy_shop", "arguments": {"shop": "a"}}
    )
    assert out == {"data": {"x": 1}}


def test_screenshot_method(monkeypatch):
    calls = _patch_sync(monkeypatch)
    ScavioClient(api_key="sk_test").extract.screenshot("https://example.com", mode="advanced")
    assert calls[0]["path"] == "/api/v1/extract/screenshot"
    assert calls[0]["json"] == {"url": "https://example.com", "mode": "advanced"}


# --- pydantic input models -------------------------------------------------------


def test_input_model_for_every_tool():
    pydantic = pytest.importorskip("pydantic")
    failures = []
    for tool in CATALOG["tools"]:
        try:
            model = tool_catalog.input_model(tool["name"])
            schema = model.model_json_schema()
            assert set(schema.get("required", [])) == set(tool["input_schema"].get("required", []))
        except Exception as exc:  # noqa: BLE001 - collect every failure
            failures.append(f"{tool['name']}: {exc}")
    assert failures == []
    assert pydantic.VERSION.startswith("2")


def test_input_model_validates_and_dumps_api_names():
    pytest.importorskip("pydantic")
    model = tool_catalog.input_model("etsy_search")
    assert model.__name__ == "EtsySearchInput"
    item = model(query="mug", sort="lowest_price")
    assert item.model_dump(by_alias=True, exclude_none=True) == {
        "query": "mug",
        "sort": "lowest_price",
    }
    with pytest.raises(Exception):
        model(sort="lowest_price")  # query is required
    with pytest.raises(Exception):
        model(query="mug", sort="not-a-sort")
    grid = tool_catalog.input_model("google_maps_geo-grid_v2")(
        query="coffee", center={"lat": 40.7, "lng": -74.0}
    )
    assert grid.model_dump(by_alias=True, exclude_none=True)["center"] == {
        "lat": 40.7,
        "lng": -74.0,
    }
