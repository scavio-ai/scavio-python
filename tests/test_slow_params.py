"""resolve_goto makes one google.search request slow: the timeout is raised to 300s for it only."""

from scavio._params import build_body
from scavio._spec import ENDPOINTS


def test_resolve_goto_is_sent_and_raises_the_timeout():
    ep = ENDPOINTS["google_search"]
    body = build_body(ep, {"query": "x"}, {"resolve_goto": True})
    assert body["resolve_goto"] is True
    assert ep.timeout_for(body, 30.0) == 300.0


def test_plain_search_keeps_the_client_timeout():
    ep = ENDPOINTS["google_search"]
    assert ep.timeout_for(build_body(ep, {"query": "x"}, {}), 30.0) is None
    assert ep.timeout_for(build_body(ep, {"query": "x"}, {"resolve_goto": False}), 30.0) is None


def test_a_longer_client_timeout_is_kept():
    ep = ENDPOINTS["google_search"]
    assert ep.timeout_for({"query": "x", "resolve_goto": True}, 600.0) is None


def test_min_timeout_endpoints_unchanged():
    slow = [ep for ep in ENDPOINTS.values() if ep.min_timeout]
    assert slow
    for ep in slow:
        assert ep.timeout_for({}, 10.0) == ep.min_timeout
        # a floor above the 30 s default raises it; a 30 s floor (canakit) keeps the default
        assert ep.timeout_for({}, 30.0) == (ep.min_timeout if ep.min_timeout > 30.0 else None)


def test_custom_search_resolve_goto_raises_the_timeout():
    ep = ENDPOINTS["google_custom_search"]
    body = build_body(ep, {"q": "x"}, {"resolve_goto": True})
    assert body["resolve_goto"] is True
    assert ep.timeout_for(body, 30.0) == 300.0
    assert ep.timeout_for(build_body(ep, {"q": "x"}, {}), 30.0) is None
