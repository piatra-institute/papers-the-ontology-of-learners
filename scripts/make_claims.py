"""Generate schema-1 claims.yaml from anchors in paper/PAPER.md and simulation/output/results.json.

Every computation claim is checked against simulation/output/results.json before writing.
Source claims keep verified: false, because only an independent referee sets verified: true.

Usage (from the repository root): python3 scripts/make_claims.py
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from decimal import Decimal, ROUND_HALF_UP, localcontext
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[1]
MD_PATH = REPO / "paper" / "PAPER.md"
BODY = MD_PATH.read_text().split("\n## References")[0]
PARAS = [" ".join(p.split()) for p in BODY.split("\n") if p.strip()]
FILE = "simulation/output/results.json"
RES = json.loads((REPO / FILE).read_text())
RUN = "analysis"
claims: list[dict] = []


def sentences(par: str) -> list[str]:
    """Split at full stops outside brackets and mathematics."""
    out, depth, math, start = [], 0, False, 0
    for i, ch in enumerate(par):
        if ch == "$":
            math = not math
        elif not math and ch in "[(":
            depth += 1
        elif not math and ch in "])":
            depth = max(0, depth - 1)
        elif ch in ".?" and depth == 0 and not math:
            after = par[i + 1:i + 3]
            if i + 1 == len(par) or (after[:1] == " " and (after[1:2].isupper() or after[1:2] in '$*"')):
                out.append(par[start:i + 1].strip())
                start = i + 2
    if start < len(par):
        out.append(par[start:].strip())
    return [s for s in out if s]


def find(anchor: str, whole: bool = False) -> str:
    pool = PARAS if whole else [s for p in PARAS for s in sentences(p)]
    hits = [s for s in pool if s.startswith(anchor)]
    if len(hits) != 1:
        raise SystemExit(f"anchor matches {len(hits)} passages: {anchor!r}")
    return hits[0]


def get(pointer: str):
    v = RES
    for k in pointer.strip("/").split("/"):
        v = v[int(k)] if isinstance(v, list) else v[k]
    return v


def parse_num(value) -> Decimal:
    raw = str(value).strip().strip("$").replace("−", "-").replace(r"\%", "%").replace(",", "")
    raw = re.sub(r"\s*(?:\\times|×)\s*10\s*\^\s*\{?([+-]?\d+)\}?", r"e\1", raw)
    raw = raw.removesuffix("%").strip()
    return Decimal(raw)


def add(claim: dict) -> None:
    if any(c["id"] == claim["id"] for c in claims):
        raise SystemExit(f"duplicate id {claim['id']}")
    claims.append(claim)


def comp(cid, anchor, values, units, conditions, whole=False, decimals=None, sig_digits=None, scale=None):
    """values: list of (reported, pointer) or (reported, pointer, opts_dict)."""
    passage = find(anchor, whole)
    for k, entry in enumerate(values):
        if len(entry) == 3:
            reported, ptr, opts = entry
        else:
            reported, ptr, opts = entry[0], entry[1], {}
        dec = opts.get("decimals", decimals)
        sig = opts.get("significant_digits", sig_digits)
        sc = opts.get("scale", scale)
        raw_val = parse_num(get(ptr)) * (parse_num(sc) if sc is not None else Decimal(1))
        want = parse_num(reported)
        if dec is not None:
            places = int(dec)
            with localcontext() as ctx:
                ctx.prec = max(50, len(raw_val.as_tuple().digits) + abs(places) + abs(raw_val.adjusted()) + 4)
                got = raw_val.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
        elif sig is not None:
            places = int(sig) - 1 - raw_val.adjusted() if raw_val else int(sig) - 1
            with localcontext() as ctx:
                ctx.prec = max(50, len(raw_val.as_tuple().digits) + abs(places) + abs(raw_val.adjusted()) + 4)
                got = raw_val.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
        else:
            got = raw_val
        if got != want:
            raise SystemExit(f"{cid}: {ptr} is {raw_val} (got {got}), reported {reported}")
        evidence = {"file": FILE, "run_id": RUN, "pointer": ptr, "reported": reported}
        if sc is not None:
            evidence["scale"] = sc
        if dec is not None:
            evidence["decimals"] = int(dec)
        if sig is not None:
            evidence["significant_digits"] = int(sig)
        evidence |= {"units": opts.get("units", units), "conditions": opts.get("conditions", conditions)}
        add({"id": f"{cid}-{k + 1}" if len(values) > 1 else cid, "kind": "computation",
             "passage": passage, "evidence": evidence})


def text(cid, kind, anchor, rationale, whole=False):
    add({"id": cid, "kind": kind, "passage": find(anchor, whole), "rationale": rationale})


def src(cid, anchor, citation, locator, depth, note, whole=False):
    evidence = {
        "citation_id": citation,
        "locator": locator,
        "verified": False,
        "verification_note": note,
        "depth": depth,
    }
    add({"id": cid, "kind": "source", "passage": find(anchor, whole), "evidence": evidence})


sys.path.insert(0, str(Path(__file__).resolve().parent))
import claims_content  # noqa: E402

claims_content.build(comp, text, src)
manuscript_sha = hashlib.sha256(MD_PATH.read_bytes()).hexdigest()
ledger = {
    "schema": 1,
    "coverage": "reviewed",
    "reviewed_manuscript_sha256": manuscript_sha,
    "claims": claims,
    "runs": [{"id": RUN, "required": True, "record": "verification/analysis.json"}],
}
(REPO / "claims.yaml").write_text(yaml.safe_dump(ledger, sort_keys=False, allow_unicode=True, width=1000))
print(f"wrote {len(claims)} claims (manuscript sha256 {manuscript_sha[:12]})")
