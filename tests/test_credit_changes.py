"""Announced credit prices: both before the date, the new one from it on."""

from __future__ import annotations

from datetime import timedelta

import pytest

from scavio import ScavioClient, _credit_changes, _tools, tool_catalog
from scavio._credit_changes import CREDITS_FROM, OWN_START, STARTS_AT, credits_now, credits_text
from scavio._spec import ENDPOINTS

BEFORE = STARTS_AT - timedelta(seconds=1)
JOB = "/api/v1/linkedin/job"


def test_price_switches_at_the_date():
    assert credits_now(JOB, 30, BEFORE) == 30
    assert credits_text(JOB, 30, BEFORE) == "30 credits (72 from January 31, 2027)"
    assert credits_now(JOB, 30, STARTS_AT) == 72
    assert credits_text(JOB, 30, STARTS_AT) == "72 credits"
    assert credits_now("/api/v1/etsy/search", 2, STARTS_AT) == 2


@pytest.mark.parametrize("path", ["/api/v1/qvc/search", "/api/v1/sallybeauty/product"])
def test_a_change_with_its_own_date(path):
    before = OWN_START - timedelta(seconds=1)
    assert credits_text(path, 1, before) == "1 credit (2 from January 10, 2027)"
    assert credits_now(path, 1, before) == 1
    assert credits_now(path, 1, OWN_START) == 2
    assert credits_now("/api/v1/redfin/search", 1, OWN_START) == 1


@pytest.mark.parametrize(
    "active, credits, text",
    [
        (False, 30, "Costs 30 credits (72 from January 31, 2027)."),
        (True, 72, "Costs 72 credits."),
    ],
)
def test_catalog_reports_the_price_of_the_day(monkeypatch, active, credits, text):
    monkeypatch.setattr(_credit_changes, "_active", lambda path, now: active)
    assert tool_catalog.describe("linkedin_job")["credits"] == credits
    listed = {t["name"]: t["credits"] for t in tool_catalog.list("linkedin")}
    assert listed["linkedin_job"] == credits
    assert _tools._summary(_tools._lookup("linkedin_job"))["credits"] == credits
    definition = tool_catalog.definitions(["linkedin_job"], format="anthropic")[0]
    assert definition["description"].endswith(text)


def test_every_change_is_in_the_catalog_and_the_docstrings():
    tools = {t["path"]: t for t in _tools._catalog()["tools"]}
    endpoints = {ep.path: ep for ep in ENDPOINTS.values()}
    client = ScavioClient(api_key="sk_test")
    for path, new in CREDITS_FROM.items():
        text = _credit_changes.announced(path, tools[path]["credits"])
        ep = endpoints[path]
        assert ep.credits == tools[path]["credits"] < new, path
        assert text in tools[path]["description"], path
        doc = " ".join(getattr(getattr(client, ep.namespace), ep.method).__doc__.split())
        assert f"Costs {text}." in doc or (ep.credits_note and text in ep.credits_note), path
    # These two moved to v2 in the SDK, where the price stays.
    assert "/api/v2/youtube/transcript" not in CREDITS_FROM
    assert "/api/v2/youtube/channel" not in CREDITS_FROM
