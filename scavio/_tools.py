"""``client.tools``: every Scavio endpoint by name, for agents and generic code.

    client.tools.search("walmart product reviews")      # rank tools for a request
    client.tools.describe("walmart_reviews")             # inputs as JSON Schema
    client.tools.call("walmart_reviews", {"product_id": "123"})
    client.tools.definitions(platforms=["costco"])       # function definitions for an LLM API
    client.tools.agent_tools()                           # three tools that reach all of them

The tool list comes from ``_catalog.json.gz``, written from the API's own route
schemas (see ``scripts/sync_catalog.py``), so it holds every public endpoint,
including ones that have no named method yet. Searching, listing and describing
run locally and are free; ``call`` bills the endpoint's credits.

``agent_tools`` is for agent frameworks: loading thousands of tool definitions
into a model would not fit, so it hands the model three - ``search_tools``,
``get_tool_details`` and ``call_tool`` - the same design as the Scavio MCP server.
Run what the model picks with ``run_agent_tool``.
"""

from __future__ import annotations

import gzip
import json
import keyword
import math
import re
import unicodedata
from functools import lru_cache
from importlib import resources
from typing import TYPE_CHECKING, Any, Dict, Iterable, Literal, Mapping, Optional, Sequence
from urllib.parse import quote

from ._credit_changes import credits_now, credits_text
from ._exceptions import ScavioError

if TYPE_CHECKING:
    from ._async_client import AsyncScavioClient
    from ._client import ScavioClient

Format = Literal["openai", "anthropic", "json_schema"]

# --- the catalog ---------------------------------------------------------------


@lru_cache(maxsize=1)
def _catalog() -> dict[str, Any]:
    raw = resources.files(__package__).joinpath("_catalog.json.gz").read_bytes()
    return json.loads(gzip.decompress(raw))


@lru_cache(maxsize=1)
def _by_name() -> dict[str, dict[str, Any]]:
    return {t["name"]: t for t in _catalog()["tools"]}


@lru_cache(maxsize=1)
def _sdk_methods() -> dict[str, str]:
    """Tool name -> ``client.<namespace>.<method>`` where a named method exists."""
    from ._spec import ENDPOINTS

    out = {}
    for key, ep in ENDPOINTS.items():
        out[key] = (
            f"client.extract.{ep.method}"
            if ep.namespace == "_core"
            else f"client.{ep.namespace}.{ep.method}"
        )
    out["extract"] = "client.extract"
    return out


def _first_sentences(text: str, limit: int) -> str:
    if len(text) <= limit:
        return text
    cut = text[:limit]
    end = cut.rfind(". ")
    return cut[: end + 1] if end > limit / 3 else cut[: cut.rfind(" ")] + "..."


def _inputs(schema: Mapping[str, Any]) -> str:
    """``query*, sort(price_low|price_high), page``: enough to call most tools without describe()."""
    required = set(schema.get("required") or [])
    props = schema.get("properties") or {}
    names = sorted(props, key=lambda n: n not in required)
    shown = []
    for name in names[:12]:
        options = "|".join(str(v) for v in props[name].get("enum") or [])
        shown.append(
            f"{name}{'*' if name in required else ''}{f'({options})' if options and len(options) <= 90 else ''}"
        )
    more = len(names) - len(shown)
    return ", ".join(shown) + (f", +{more} more" if more > 0 else "")


def _summary(tool: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "name": tool["name"],
        "platform": tool["platform"],
        "title": tool["title"],
        "credits": credits_now(tool["path"], tool["credits"]),
        "description": _first_sentences(tool["description"], 300),
        "inputs": _inputs(tool["input_schema"]),
    }


# --- search ----------------------------------------------------------------------
# A port of the Scavio MCP server's search_tools ranking (mcp/src/lib/tool-search.ts):
# word matching with field weights, synonyms, site names and topic hints. No model,
# no network call.

_STOPWORDS = frozenset(
    (
        "a an and any are as at be by can did do does for from get give has have how i in into is it its list look me my near of on or our "
        "out per please pull s see show some that the their them there these this those to under up us using want was what when where which "
        "who with you your data information info find fetch retrieve lookup details detail current latest scrape scraper api tool tools com www http https"
    ).split()
)

_SYNONYMS: dict[str, tuple[str, ...]] = {
    "transcribe": ("transcript",),
    "transcription": ("transcript",),
    "caption": ("transcript",),
    "subtitle": ("transcript",),
    "stock": ("availability",),
    "availability": ("stock",),
    "available": ("availability", "stock"),
    "inventory": ("stock", "availability"),
    "pickup": ("availability", "stock"),
    "cost": ("price",),
    "pricing": ("price",),
    "price": ("product",),
    "spec": ("product",),
    "asin": ("product",),
    "item": ("product",),
    "listing": ("item", "product"),
    "sale": ("deal",),
    "discount": ("deal",),
    "promotion": ("deal",),
    "special": ("deal",),
    "offer": ("deal",),
    "deal": ("special",),
    "sold": ("sale",),
    "rating": ("review",),
    "feedback": ("review",),
    "score": ("review",),
    "reply": ("comment",),
    "replie": ("comment",),
    "follower": ("profile",),
    "bio": ("profile",),
    "profile": ("user",),
    "account": ("user", "profile"),
    "creator": ("user", "profile"),
    "influencer": ("user",),
    "post": ("video", "tweet"),
    "upload": ("video",),
    "song": ("music",),
    "sound": ("music",),
    "chart": ("trending",),
    "popular": ("trending",),
    "trend": ("trending",),
    "salary": ("salarie",),
    "pay": ("salarie",),
    "employee": ("company",),
    "email": ("enrich",),
    "phone": ("enrich", "map"),
    "contact": ("enrich",),
    "shop": ("seller", "store"),
    "merchant": ("seller",),
    "vendor": ("seller", "supplier"),
    "warehouse": ("store",),
    "location": ("store",),
    "branch": ("store",),
    "interest": ("trend",),
    "popularity": ("trend",),
    "opinion": ("comment", "review"),
    "saying": ("comment",),
    "newest": ("post",),
    "webpage": ("url", "extract"),
    "page": ("url",),
    "article": ("url", "extract"),
    "markdown": ("url", "extract"),
    "read": ("extract",),
    "website": ("url",),
    "sitemap": ("map",),
    "serp": ("google",),
    "ranking": ("google",),
    "filing": ("sec",),
    "worth": ("value",),
    "history": ("price",),
    "value": ("worth",),
    "leaderboard": ("best",),
    "bestseller": ("best",),
}

# (words, platforms, strong): a subject people ask for without naming a site. Strong subjects
# decide the site even when another brand is named ("salaries at Amazon").
_TOPICS: tuple[tuple[str, str, bool], ...] = (
    ("ad ads advertiser advertisers advertising advert adverts", "metaads googleads", True),
    ("salary salaries payroll", "glassdoor", True),
    ("traffic visits visitors pageviews", "similarweb", True),
    ("comparison compare cheapest", "google", False),
    (
        "home homes house houses apartment apartments condo realty mls property properties",
        "zillow realtor redfin trulia",
        False,
    ),
    ("rent rental rentals renting", "zillow apartmentlist rentcom hotpads", False),
    ("flat flats uk", "rightmove", False),
    ("flight flights airfare airline hotel hotels lodging", "google booking expedia", False),
    (
        "car cars vehicle vehicles suv truck trucks sedan dealership",
        "carscom cargurus autotrader carmax kbb",
        False,
    ),
    ("job jobs hiring vacancy vacancies career careers", "indeed linkedin", False),
    ("pay employer", "glassdoor", False),
    (
        "restaurant restaurants plumber plumbers dentist dentists business businesses local nearby leads",
        "google yelp",
        False,
    ),
    ("email emails phone contact contacts enrich enrichment", "company google", False),
    ("filing filings 10k 10q edgar", "sec", False),
    ("tweet tweets retweet retweets retweeters", "x", False),
    ("subreddit subreddits upvotes", "reddit", False),
    ("tiktoker tiktokers", "tiktok", False),
    ("asin", "amazon", False),
    ("webpage website url urls sitemap article blog crawl markdown", "extract", False),
    ("serp seo news trends trending shopping maps", "google", False),
    ("pokemon mtg magic tcg card cards", "tcgplayer", False),
    ("saas software", "g2 capterra", False),
    ("sneaker sneakers", "stockx goat", False),
)

# Site names that are also everyday words: a mention is a hint, not proof.
_COMMON_WORD_SITES = frozenset(
    "target gap action coach canon brother x metro natura jumbo scan boots marks compass supreme goat reverb sec batch "
    "extract company otto next dell lg argos coles gemini discogs shopify scheels crocs revolve".split()
)

# The platforms most requests are about; a small tie-break when no site is named.
_COMMON = frozenset(
    "extract batch company google youtube amazon walmart reddit tiktok tiktokshop instagram x".split()
)


def _stem(word: str) -> str:
    if len(word) > 4 and word.endswith("ies"):
        return word[:-3] + "ie"
    if len(word) > 4 and re.search(r"(?:ss|x|ch|sh)es$", word):
        return word[:-2]
    if len(word) > 3 and word.endswith("s") and not word.endswith("ss"):
        return word[:-1]
    return word


def _words(text: str) -> list[str]:
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = re.sub(r"['\u2019]", "", text).replace("&", " and ")
    return [w for w in re.split(r"[^a-z0-9]+", text) if w]


def _squash(text: str) -> str:
    return "".join(_words(text))


def _tokens(text: str) -> list[str]:
    return [_stem(w) for w in _words(text) if w not in _STOPWORDS]


class _Index:
    def __init__(
        self, tools: Sequence[Mapping[str, Any]], platforms: Mapping[str, Mapping[str, Any]]
    ) -> None:
        self.aliases: dict[str, str] = {}
        for key, info in platforms.items():
            for alias in [key, *info.get("aliases", [])]:
                self.aliases[_squash(alias)] = _squash(key)
        self.topics: dict[str, dict[str, float]] = {}
        self.strong: dict[str, set[str]] = {}
        for words, sites, strong in _TOPICS:
            for word in words.split():
                at = self.topics.setdefault(_stem(word), {})
                for i, site in enumerate(sites.split()):
                    at[site] = max(at.get(site, 0.0), 4 - i * 0.5)
                if strong:
                    self.strong[_stem(word)] = set(sites.split())
        self.entries: list[tuple[Mapping[str, Any], str, dict[str, float], set[str]]] = []
        name_words: set[str] = set()
        seen: dict[str, int] = {}
        for tool in tools:
            weights: dict[str, float] = {}

            def add(text: str, weight: float) -> None:
                for t in set(_tokens(text)):
                    weights[t] = max(weights.get(t, 0.0), weight)

            lead, rest = _split_lead(tool["description"])
            add(rest, 0.4)
            add(" ".join((tool["input_schema"].get("properties") or {})).replace("_", " "), 0.5)
            add(lead, 1.5)
            add(tool["title"], 4)
            add(tool["name"].replace("_", " "), 4)
            names = set(_tokens(tool["name"].replace("_", " ")))
            name_words |= names
            for t in weights:
                seen[t] = seen.get(t, 0) + 1
            self.entries.append((tool, _squash(tool["platform"]), weights, names))
        self.name_words = name_words
        self.idf = {t: math.log(1 + len(tools) / n) for t, n in seen.items()}

    def sites(self, query: str) -> tuple[list[str], set[str]]:
        """Sites named in the request. Longest name wins, so "tiktok shop" is not also "tiktok"."""
        words = _words(query)
        keys: list[str] = []
        used: set[str] = set()
        taken: set[int] = set()
        for size in range(min(5, len(words)), 0, -1):
            for i in range(0, len(words) - size + 1):
                span = range(i, i + size)
                if any(n in taken for n in span):
                    continue
                key = self.aliases.get("".join(words[i : i + size]))
                if not key:
                    continue
                for n in span:
                    taken.add(n)
                    used.add(_stem(words[n]))
                if key not in keys:
                    keys.append(key)
        return keys, used

    def search(
        self, query: str, limit: int, scope: Optional[set[str]] = None
    ) -> list[Mapping[str, Any]]:
        keys, used = self.sites(query)
        asked = [t for t in _tokens(query) if t not in used]
        wanted: dict[str, float] = {}
        topics: dict[str, float] = {}
        strong: set[str] = set()
        for t in asked:
            wanted[t] = 1.0
            strong |= self.strong.get(t, set())
            for site, w in self.topics.get(t, {}).items():
                topics[site] = max(topics.get(site, 0.0), w)
        for t in asked:
            for s in _SYNONYMS.get(t, ()):
                wanted.setdefault(s, 0.5)
        subjects = sum(1 for t in asked if t not in self.name_words and t not in _SYNONYMS)
        certain = any(k not in _COMMON_WORD_SITES for k in keys)
        scored = []
        for tool, platform, weights, names in self.entries:
            if scope is not None and platform not in scope:
                continue
            score = 0.0
            for t, w in wanted.items():
                field = weights.get(t)
                if field:
                    score += w * field * min(self.idf.get(t, 0.0), 4)
            if platform in keys:
                score += 10 if certain and platform in _COMMON_WORD_SITES else 30
            elif platform in strong:
                score += 32
            elif not keys:
                score += topics.get(platform, 0.0) * 3
                if platform in _COMMON:
                    score += 1.5
            if score <= 0:
                continue
            if "search" in names:
                score += 4 + min(subjects, 2) * 2
            for t in names:
                if t != "search" and t not in wanted and t not in used:
                    score -= 1.2
            scored.append((score, tool))
        scored.sort(key=lambda s: (-s[0], len(s[1]["name"])))
        return [tool for _, tool in scored[:limit]]


def _split_lead(description: str) -> tuple[str, str]:
    """The first sentence (weighted higher) and the rest."""
    parts = re.split(r"(?<=[.:;])\s", description, maxsplit=1)
    return parts[0], parts[1] if len(parts) > 1 else ""


@lru_cache(maxsize=1)
def _index() -> _Index:
    data = _catalog()
    return _Index(data["tools"], data["platforms"])


# --- the public catalog API (no client needed) ------------------------------------


def _scope(platforms: Optional[Iterable[str]]) -> Optional[set[str]]:
    if platforms is None:
        return None
    if isinstance(platforms, str):
        platforms = [platforms]
    known = _catalog()["platforms"]
    out = set()
    for p in platforms:
        key = _index().aliases.get(_squash(p))
        if key is None:
            raise ScavioError(
                f'Unknown platform "{p}". Known platforms: {", ".join(sorted(known))}.'
            )
        out.add(key)
    return out


class ToolCatalog:
    """Search, list and describe every Scavio tool. Runs locally; nothing here is billed."""

    @property
    def count(self) -> int:
        return _catalog()["count"]

    def platforms(self) -> dict[str, str]:
        """Platform key -> display name, e.g. ``{"homedepot": "Home Depot", ...}``."""
        return {k: v["name"] for k, v in _catalog()["platforms"].items()}

    def search(
        self, query: str, *, platforms: Optional[Iterable[str]] = None, limit: int = 8
    ) -> list[dict[str, Any]]:
        """Tools for a plain-language request, best first, with their inputs summarised.

        Name the site when you know it ("walmart product reviews"). ``platforms``
        restricts the search to those sites.
        """
        if not query or not query.strip():
            raise ScavioError("query must be a non-empty string")
        return [
            _summary(t) for t in _index().search(query, max(1, min(limit, 50)), _scope(platforms))
        ]

    def list(self, platform: Optional[str] = None) -> list[dict[str, Any]]:
        """Every tool (or one platform's) as ``{name, platform, title, credits}``."""
        scope = _scope(platform) if platform else None
        return [
            {
                "name": t["name"],
                "platform": t["platform"],
                "title": t["title"],
                "credits": credits_now(t["path"], t["credits"]),
            }
            for t in _catalog()["tools"]
            if scope is None or _squash(t["platform"]) in scope
        ]

    def describe(self, name: str) -> dict[str, Any]:
        """One tool in full: description, credits, HTTP method and path, and its inputs as JSON Schema."""
        tool = _lookup(name)
        out = {k: v for k, v in tool.items() if k != "locations"}
        out["credits"] = credits_now(tool["path"], tool["credits"])
        method = _sdk_methods().get(tool["name"])
        if method:
            out["sdk_method"] = method
        return out

    def input_model(self, name: str) -> Any:
        """A pydantic model of one tool's inputs, for frameworks that take a model, not JSON Schema.

        Field names that are not valid identifiers, or clash with pydantic's own attributes,
        get a safe name and keep the API's name as their alias, so dump instances with
        ``model_dump(by_alias=True, exclude_none=True)``. Needs ``pydantic`` (v2) installed.
        """
        tool = _lookup(name)
        return _pydantic_model(_class_name(tool["name"]), tool["input_schema"], tool["title"])

    def definitions(
        self,
        names: Optional[Iterable[str]] = None,
        *,
        platforms: Optional[Iterable[str]] = None,
        format: Format = "openai",
    ) -> list[dict[str, Any]]:
        """Function definitions for an LLM API, for named tools and/or whole platforms.

        ``format`` is ``"openai"`` (Chat Completions ``tools``), ``"anthropic"``
        (Messages ``tools``) or ``"json_schema"`` (name, description, parameters).
        Pick a few platforms: every tool at once is far more than a model can take.
        """
        chosen: dict[str, Mapping[str, Any]] = {}
        for n in names or []:
            tool = _lookup(n)
            chosen[tool["name"]] = tool
        scope = _scope(platforms)
        if scope:
            for t in _catalog()["tools"]:
                if _squash(t["platform"]) in scope:
                    chosen[t["name"]] = t
        if not chosen:
            raise ScavioError("name at least one tool or platform")
        return [
            _definition(t["name"], _description(t), t["input_schema"], format)
            for t in chosen.values()
        ]


# --- pydantic models from JSON Schema ------------------------------------------------


def _class_name(name: str) -> str:
    return (
        "".join(part[:1].upper() + part[1:] for part in re.split(r"[^A-Za-z0-9]+", name) if part)
        + "Input"
    )


def _pydantic_type(schema: Mapping[str, Any], name: str, depth: int = 0) -> Any:
    from typing import List, Literal, Union  # noqa: F401 - used to build annotations

    if not isinstance(schema, Mapping) or depth > 5:
        return Any
    if "enum" in schema and schema["enum"]:
        return Literal[tuple(schema["enum"])]  # type: ignore[misc]
    for key in ("anyOf", "oneOf"):
        if key in schema:
            options = [
                _pydantic_type(s, name, depth + 1) for s in schema[key] if s.get("type") != "null"
            ]
            unique = list(dict.fromkeys(options))
            if not unique:
                return Any
            return unique[0] if len(unique) == 1 else Union[tuple(unique)]  # type: ignore[valid-type]
    kind = schema.get("type")
    if isinstance(kind, list):
        kind = next((k for k in kind if k != "null"), None)
    if kind == "string":
        return str
    if kind == "integer":
        return int
    if kind == "number":
        return float
    if kind == "boolean":
        return bool
    if kind == "array":
        return List[_pydantic_type(schema.get("items") or {}, name + "Item", depth + 1)]  # type: ignore[misc]
    if kind == "object" and schema.get("properties"):
        return _pydantic_model(name, schema, None, depth + 1)
    if kind == "object":
        return Dict[str, Any]
    return Any


_RESERVED = re.compile(
    r"^(model_.*|schema|json|copy|dict|construct|validate|fields|parse_.*|from_orm|update_forward_refs)$"
)


def _pydantic_model(
    class_name: str, schema: Mapping[str, Any], doc: Optional[str], depth: int = 0
) -> Any:
    try:
        from pydantic import ConfigDict, Field, create_model
    except ImportError as exc:  # pragma: no cover - depends on the environment
        raise ScavioError("input_model() needs pydantic: pip install pydantic") from exc
    required = set(schema.get("required") or [])
    fields: Dict[str, Any] = {}
    for key, prop in (schema.get("properties") or {}).items():
        attr = re.sub(r"\W", "_", key)
        if not attr or attr[0].isdigit() or _RESERVED.match(attr) or keyword.iskeyword(attr):
            attr = f"field_{attr}"
        annotation = _pydantic_type(prop, class_name + _class_name(key)[:-5], depth)
        extra: Dict[str, Any] = (
            {"description": prop.get("description")} if isinstance(prop, Mapping) else {}
        )
        if attr != key:
            extra["alias"] = key
        if key in required:
            fields[attr] = (annotation, Field(..., **extra))
        else:
            fields[attr] = (Optional[annotation], Field(None, **extra))
    model = create_model(
        class_name, __config__=ConfigDict(populate_by_name=True, extra="allow"), **fields
    )
    if doc:
        model.__doc__ = doc
    return model


def _lookup(name: str) -> dict[str, Any]:
    tool = _by_name().get(name)
    if tool is None:
        near = [t["name"] for t in _index().search(name.replace("_", " ").replace(".", " "), 5)]
        hint = f" Closest: {', '.join(near)}." if near else ""
        raise ScavioError(f'No Scavio tool named "{name}".{hint} Use tools.search() to find one.')
    return tool


def _description(tool: Mapping[str, Any]) -> str:
    credits = tool["credits"]
    price = f"Costs {credits_text(tool['path'], credits)}." if credits else "Free."
    return f"{_first_sentences(tool['description'], 900)} {price}"


def _definition(
    name: str, description: str, schema: Mapping[str, Any], format: Format
) -> dict[str, Any]:
    if format == "openai":
        return {
            "type": "function",
            "function": {"name": name, "description": description, "parameters": schema},
        }
    if format == "anthropic":
        return {"name": name, "description": description, "input_schema": schema}
    if format == "json_schema":
        return {"name": name, "description": description, "parameters": schema}
    raise ScavioError(f'Unknown format "{format}": use "openai", "anthropic" or "json_schema".')


def _request(
    name: str, arguments: Optional[Mapping[str, Any]]
) -> tuple[str, str, Optional[dict], Optional[dict]]:
    """(method, path, json body, query) for one tool call. Checks required inputs before any request."""
    tool = _lookup(name)
    args = {k: v for k, v in dict(arguments or {}).items() if v is not None}
    schema = tool["input_schema"]
    missing = [r for r in schema.get("required") or [] if r not in args]
    if missing:
        raise ScavioError(
            f"{tool['name']} needs {', '.join(missing)}. Inputs: {_inputs(schema)}. "
            "Use tools.describe() for the full schema. Nothing was charged."
        )
    locations = tool.get("locations") or {}
    path = tool["path"]
    query: dict[str, str] = {}
    for key, where in locations.items():
        if key not in args:
            continue
        value = args.pop(key)
        if where == "path":
            path = path.replace("{" + key + "}", quote(str(value), safe=""))
        else:
            query[key] = str(value).lower() if isinstance(value, bool) else str(value)
    if tool["method"] == "POST":
        return "POST", path, args, query or None
    return tool["method"], path, None, {**query, **{k: str(v) for k, v in args.items()}} or None


# --- the three agent tools --------------------------------------------------------

_AGENT_TOOLS: tuple[tuple[str, str, dict[str, Any]], ...] = (
    (
        "search_tools",
        "Find Scavio tools for a task. Scavio reads live public web data from {platforms} platforms: search "
        "engines, social networks, online stores, real estate, cars, jobs, travel and more. Describe the data "
        "you need and name the site when you know it, e.g. 'walmart product reviews' or 'homes for sale "
        "zillow'. Returns tool names with their inputs (* = required, allowed values in brackets) to run "
        "with call_tool. Free.",
        {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "What you need, with the site name if known.",
                },
                "limit": {
                    "type": "integer",
                    "minimum": 1,
                    "maximum": 20,
                    "description": "Tools to return, default 8.",
                },
            },
            "required": ["query"],
        },
    ),
    (
        "get_tool_details",
        "The full input schema and description of one Scavio tool, by the name search_tools returned. "
        "Use it when the inputs search_tools showed are not enough. Free.",
        {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "Tool name, e.g. walmart_reviews."}
            },
            "required": ["name"],
        },
    ),
    (
        "call_tool",
        "Run one Scavio tool by name with its arguments and return the live data as JSON. Uses the "
        "credits stated in the tool's description; inputs the tool refuses come back with its schema "
        "and are not charged.",
        {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "Tool name from search_tools."},
                "arguments": {
                    "type": "object",
                    "description": "The tool's inputs.",
                    "additionalProperties": True,
                },
            },
            "required": ["name"],
        },
    ),
)


def agent_tool_specs() -> list[dict[str, Any]]:
    """The three agent tools as ``{name, description, parameters}`` (JSON Schema)."""
    count = len(_catalog()["platforms"])
    return [
        {"name": n, "description": d.format(platforms=count), "parameters": p}
        for n, d, p in _AGENT_TOOLS
    ]


def _agent_local(name: str, arguments: Mapping[str, Any]) -> Optional[dict[str, Any]]:
    """search_tools and get_tool_details, which never touch the network. None for call_tool."""
    if name == "search_tools":
        query = str(arguments.get("query") or "").strip()
        if not query:
            return {"error": "query is required"}
        hits = TOOL_CATALOG.search(
            query, limit=int(arguments.get("limit") or 8), platforms=arguments.get("platforms")
        )
        if not hits:
            return {
                "tools": [],
                "note": "Nothing matched. Try the site name plus one word for the data. extract reads any web page.",
            }
        return {"tools": hits}
    if name == "get_tool_details":
        try:
            return TOOL_CATALOG.describe(str(arguments.get("name") or ""))
        except ScavioError as exc:
            return {"error": str(exc)}
    if name == "call_tool":
        return None
    return {
        "error": f'Unknown agent tool "{name}": use search_tools, get_tool_details or call_tool.'
    }


def _call_error(exc: Exception, name: str) -> dict[str, Any]:
    out: dict[str, Any] = {"error": str(exc)}
    status = getattr(exc, "status_code", None)
    if status is not None:
        out["status"] = status
    if status in (400, 422) and name in _by_name():
        out["input_schema"] = _by_name()[name]["input_schema"]
    return out


TOOL_CATALOG = ToolCatalog()


class ToolsNamespace(ToolCatalog):
    """``client.tools``: the catalog plus ``call`` and the agent tools, on a client."""

    def __init__(self, client: "ScavioClient") -> None:
        self._client = client

    def call(self, name: str, arguments: Optional[Mapping[str, Any]] = None) -> dict[str, Any]:
        """Run one tool by name. Bills the tool's credits; returns the API response."""
        method, path, body, query = _request(name, arguments)
        return self._client._send(method, path, json=body, params=query)

    def agent_tools(self, format: Format = "json_schema") -> list[dict[str, Any]]:
        """search_tools, get_tool_details and call_tool as function definitions in ``format``."""
        return [
            _definition(s["name"], s["description"], s["parameters"], format)
            for s in agent_tool_specs()
        ]

    def run_agent_tool(
        self, name: str, arguments: Optional[Mapping[str, Any]] = None
    ) -> dict[str, Any]:
        """Run one of the three agent tools. Errors come back as ``{"error": ...}`` for the model to read."""
        args = dict(arguments or {})
        local = _agent_local(name, args)
        if local is not None:
            return local
        tool = str(args.get("name") or "")
        try:
            return self.call(tool, args.get("arguments") or {})
        except ScavioError as exc:
            return _call_error(exc, tool)


class AsyncToolsNamespace(ToolCatalog):
    """``client.tools`` on the async client: same surface, ``call`` and ``run_agent_tool`` awaitable."""

    def __init__(self, client: "AsyncScavioClient") -> None:
        self._client = client

    async def call(
        self, name: str, arguments: Optional[Mapping[str, Any]] = None
    ) -> dict[str, Any]:
        """Run one tool by name. Bills the tool's credits; returns the API response."""
        method, path, body, query = _request(name, arguments)
        return await self._client._send(method, path, json=body, params=query)

    def agent_tools(self, format: Format = "json_schema") -> list[dict[str, Any]]:
        """search_tools, get_tool_details and call_tool as function definitions in ``format``."""
        return [
            _definition(s["name"], s["description"], s["parameters"], format)
            for s in agent_tool_specs()
        ]

    async def run_agent_tool(
        self, name: str, arguments: Optional[Mapping[str, Any]] = None
    ) -> dict[str, Any]:
        """Run one of the three agent tools. Errors come back as ``{"error": ...}`` for the model to read."""
        args = dict(arguments or {})
        local = _agent_local(name, args)
        if local is not None:
            return local
        tool = str(args.get("name") or "")
        try:
            return await self.call(tool, args.get("arguments") or {})
        except ScavioError as exc:
            return _call_error(exc, tool)
