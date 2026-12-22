#!/usr/bin/env python3
"""Keep the SDK in step with the API's tool catalog.

The catalog (``scavio/_catalog.json.gz``) lists every public API tool with its full
input schema. It is written by the API repo's ``scripts/gen-sdk-catalog.ts`` and
powers ``client.tools`` (search, describe and call any endpoint by name).

Usage:
    python scripts/sync_catalog.py --catalog catalog.json   # copy it in
    python scripts/sync_catalog.py --emit     # add typed methods for new tools
    python scripts/sync_catalog.py --check    # CI: fail if a tool has no method

``--emit`` writes a typed ``Endpoint`` into ``scavio/_spec.py`` for every catalog
tool the spec does not have yet (and a namespace for a new platform), so each new
endpoint also gets a named method. Review the generated text, then run
``python scripts/gen_namespaces.py``.
"""

from __future__ import annotations

import argparse
import gzip
import importlib.util
import json
import keyword
import re
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "scavio" / "_catalog.json.gz"
SPEC = ROOT / "scavio" / "_spec.py"
GEN = ROOT / "scripts" / "gen_namespaces.py"
CLIENTS = {
    ROOT / "scavio" / "_client.py": "_{}Namespace",
    ROOT / "scavio" / "_async_client.py": "_Async{}Namespace",
}

# Served by the hand-written client.batch and client.extract job helpers, not by spec methods.
HANDWRITTEN = re.compile(r"^/api/v1/(batch(/.*)?|extract/(crawl|batch)/\{id\})$")

# Platforms whose path key is not the namespace the SDK uses for them.
NEW_NAMESPACES = {"ads": ("ads", "Ads")}


def load_catalog() -> dict:
    return json.loads(gzip.decompress(CATALOG.read_bytes()))


def load_spec():
    spec = importlib.util.spec_from_file_location("_scavio_spec", SPEC)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def norm(path: str) -> str:
    return re.sub(r"\{[^}]*\}", "*", path)


def missing_tools(catalog: dict, spec) -> list[dict]:
    have = {norm(ep.path) for ep in spec.ENDPOINTS.values()}
    return [
        t
        for t in catalog["tools"]
        if norm(t["path"]) not in have and not HANDWRITTEN.match(t["path"])
    ]


# --- code generation -------------------------------------------------------------


def _type(schema: dict) -> str:
    if "enum" in schema:
        values = schema["enum"]
        if all(isinstance(v, str) for v in values):
            return "Literal[" + ", ".join(json.dumps(v) for v in values) + "]"
        if all(isinstance(v, int) and not isinstance(v, bool) for v in values):
            return "Literal[" + ", ".join(str(v) for v in values) + "]"
        return "Any"
    for key in ("anyOf", "oneOf"):
        if key in schema:
            parts: list[str] = []
            for sub in schema[key]:
                t = _type(sub)
                if t not in parts:
                    parts.append(t)
            if "Any" in parts:
                return "Any"
            return parts[0] if len(parts) == 1 else "Union[" + ", ".join(parts) + "]"
    t = schema.get("type")
    if t == "string":
        return "str"
    if t == "integer":
        return "int"
    if t == "number":
        return "float"
    if t == "boolean":
        return "bool"
    if t == "array":
        return f"list[{_type(schema.get('items') or {})}]"
    if t == "object":
        return "dict[str, Any]"
    return "Any"


def _doc(name: str, schema: dict) -> str:
    text = (schema.get("description") or "").strip()
    example = schema.get("example")
    if not text:
        text = name.replace("_", " ").capitalize() + "."
    if example is not None and "e.g." not in text and len(json.dumps(example)) <= 80:
        text = text.rstrip(".") + f" (e.g. {json.dumps(example)})."
    return " ".join(text.split())


def _arg(name: str) -> str:
    arg = re.sub(r"\W", "_", name)
    if arg[0].isdigit():
        arg = "p_" + arg
    if keyword.iskeyword(arg):
        arg += "_"
    return arg


def _method(tool: dict) -> str:
    rest = tool["path"].split("/")[4:]
    return (
        "_".join(re.sub(r"\W", "_", seg) for seg in rest if not seg.startswith("{"))
        or tool["platform"]
    )


def _endpoint_code(tool: dict, namespace: str, method: str) -> str:
    schema = tool["input_schema"]
    required = set(schema.get("required") or [])
    props = schema.get("properties") or {}
    order = [n for n in props if n in required] + [n for n in props if n not in required]
    params = []
    for name in order:
        sub = props[name]
        arg = _arg(name)
        typ = _type(sub)
        annotation = typ if name in required else f"Optional[{typ}]"
        bits = [json.dumps(arg), json.dumps(annotation)]
        if arg != name:
            bits.append(f"wire={json.dumps(name)}")
        if name in required:
            bits.append("required=True")
        bits.append(f"doc={json.dumps(_doc(name, sub))}")
        params.append(f"            Param({', '.join(bits)}),")
    credits = tool["credits"] if isinstance(tool["credits"], int) else 0
    lines = [
        "    Endpoint(",
        f"        key={json.dumps(tool['name'])},",
        f"        namespace={json.dumps(namespace)},",
        f"        method={json.dumps(method)},",
        f"        http={json.dumps(tool['method'])},",
        f"        path={json.dumps(tool['path'])},",
        f"        summary={json.dumps(' '.join(tool['description'].split()))},",
        "        params=(",
        *params,
        "        ),",
        f"        credits={credits},",
        "    ),",
    ]
    return "\n".join(lines)


def emit(catalog: dict, spec) -> None:
    missing = missing_tools(catalog, spec)
    if not missing:
        print("nothing to add: every catalog tool has a spec endpoint")
        return
    by_segment = {}
    for ep in spec.ENDPOINTS.values():
        by_segment.setdefault(ep.path.split("/")[3], ep.namespace)
    taken = {(ep.namespace, ep.method) for ep in spec.ENDPOINTS.values()}
    blocks: list[str] = []
    new_ns: dict[str, tuple[str, str]] = {}
    for tool in missing:
        segment = tool["platform"]
        namespace = by_segment.get(segment)
        if namespace is None:
            namespace, cls = NEW_NAMESPACES.get(
                segment, (_arg(segment), segment.title().replace("-", ""))
            )
            name = catalog["platforms"][segment]["name"]
            new_ns[namespace] = (cls, name)
            by_segment[segment] = namespace
        method = _method(tool)
        if (namespace, method) in taken:
            method = f"{method}_{tool['method'].lower()}"
        taken.add((namespace, method))
        blocks.append(_endpoint_code(tool, namespace, method))

    spec_text = SPEC.read_text()
    tag = catalog["generated"]
    # A second --emit on the same catalog date must not reuse the first one's
    # tuple name: the later assignment would silently replace the earlier
    # tuple, dropping its endpoints (2026-12-21, two Walmart methods lost).
    base_tag = tag
    n = 2
    while f"_CATALOG_{tag.replace('-', '_')}_ENDPOINTS: tuple" in spec_text:
        tag = f"{base_tag}-{n}"
        n += 1
    block = (
        f"\n# ====== {tag}: generated from the API catalog by scripts/sync_catalog.py ======\n"
        "# Typed from the API's own request schemas. Edit freely: --emit only adds\n"
        "# what is missing.\n"
        f"_CATALOG_{tag.replace('-', '_')}_ENDPOINTS: tuple[Endpoint, ...] = (\n"
        + "\n".join(blocks)
        + "\n)\n\n\n"
    )
    anchor = "_ENDPOINTS: tuple[Endpoint, ...] = (\n"
    assert spec_text.count("\n" + anchor) == 1
    spec_text = spec_text.replace("\n" + anchor, block + anchor, 1)
    spread = f"    *_CATALOG_{tag.replace('-', '_')}_ENDPOINTS,\n"
    spec_text = spec_text.replace(
        "    *_SHOPEE_ENDPOINTS,\n", "    *_SHOPEE_ENDPOINTS,\n" + spread, 1
    )
    if new_ns:
        start = spec_text.index("\nNAMESPACES: tuple[str, ...] = (\n")
        end = spec_text.index("\n)\n", start)
        spec_text = spec_text[:end] + "".join(f'\n    "{ns}",' for ns in new_ns) + spec_text[end:]
    SPEC.write_text(spec_text)

    if new_ns:
        gen = GEN.read_text()
        start = gen.index("\n_NS_META = {\n")
        end = gen.index("\n}\n", start)
        meta = "".join(
            f'\n    "{ns}": (\n        {json.dumps(cls)},\n        {_wrapped(describe(catalog, seg_for(catalog, ns, name), name))},\n    ),'
            for ns, (cls, name) in new_ns.items()
        )
        GEN.write_text(gen[:end] + meta + gen[end:])
        for path, pattern in CLIENTS.items():
            text = path.read_text()
            # New attributes follow the spec's last namespace: both lists share one order.
            last = re.search(rf"\n        self\.{spec.NAMESPACES[-1]} = (\w+)\(self\)", text)
            assert last, path
            anchor_cls = last.group(1)
            imports = "".join(f"\n    {pattern.format(cls)}," for cls, _ in new_ns.values())
            text = text.replace(f"\n    {anchor_cls},", f"\n    {anchor_cls},{imports}", 1)
            attrs = "".join(
                f"\n        self.{ns} = {pattern.format(cls)}(self)"
                for ns, (cls, _) in new_ns.items()
            )
            line = last.group(0)
            text = text.replace(line, line + attrs, 1)
            path.write_text(text)
    print(f"added {len(blocks)} endpoints; new namespaces: {', '.join(new_ns) or 'none'}")


def _wrapped(text: str) -> str:
    """A long description as implicit string concatenation, 8-space indent."""
    parts = textwrap.wrap(text, width=86, drop_whitespace=False)
    return "\n        ".join(json.dumps(p) for p in parts)


def seg_for(catalog: dict, namespace: str, name: str) -> str:
    for key, platform in catalog["platforms"].items():
        if platform["name"] == name:
            return key
    return namespace


def describe(catalog: dict, segment: str, name: str) -> str:
    tools = [t for t in catalog["tools"] if t["platform"] == segment]
    titles = [t["title"].replace(name, "").strip() or t["title"] for t in tools]
    return f"{name} endpoints ({len(tools)}): " + ", ".join(titles) + "."


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "--catalog", type=Path, help="Copy this catalog.json in as scavio/_catalog.json.gz."
    )
    parser.add_argument(
        "--emit", action="store_true", help="Add typed endpoints for catalog tools the spec lacks."
    )
    parser.add_argument(
        "--check", action="store_true", help="Exit 1 if a catalog tool has no spec endpoint."
    )
    args = parser.parse_args()
    if args.catalog:
        data = json.loads(args.catalog.read_text())
        CATALOG.write_bytes(
            gzip.compress(json.dumps(data, separators=(",", ":")).encode(), mtime=0)
        )
        print(f"wrote {CATALOG.relative_to(ROOT)}: {data['count']} tools")
    catalog = load_catalog()
    if args.emit:
        emit(catalog, load_spec())
    if args.check:
        missing = missing_tools(catalog, load_spec())
        if missing:
            print(
                "catalog tools with no SDK method:\n  "
                + "\n  ".join(t["method"] + " " + t["path"] for t in missing)
            )
            return 1
        print(f"every one of the {catalog['count']} catalog tools has an SDK method")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
