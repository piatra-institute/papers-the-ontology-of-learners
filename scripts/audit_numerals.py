"""Exhaustive numeral audit for paper/PAPER.md, with no allowlist.

Every token of the body that contains a digit, and every number word, must be accounted for in one of
three ways:

1. it is the value reported by a computation claim, at a place inside that claim's passage;
2. it lies inside the passage of a claim of another kind (definition, interpretation, assumption, source),
   which carries a rationale or a source note;
3. it is a structural number (a heading, or a reference to a section, lemma, proposition, theorem, corollary,
   figure or table) and it resolves: heading numbers must run in order and every reference must point to an
   existing target.

Usage (from the repository root): python3 scripts/audit_numerals.py   (exit 1 if unbound)
"""
from __future__ import annotations

import re
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
WORDS = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
         "seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred hundreds "
         "thousand thousands million millions billion billions half halves twice thrice dozen dozens first second "
         "third fourth fifth sixth seventh eighth ninth tenth ones").split()
WORD_RE = re.compile(r"\b(" + "|".join(WORDS) + r")\b", re.I)
DIGIT_RE = re.compile(r"[^\s()\[\],;:|{}$=^\\/]*\d(?:[^\s()\[\],;:|{}$=^\\/]|,(?=\d{3}(?!\d)))*")
STRUCT_RE = re.compile(
    r"\b(Section|Sections|Lemma|Lemmas|Proposition|Propositions|Theorem|Theorems|Corollary|Corollaries|Figure|Figures|Table|Tables) "
    r"(\d+(?:\.\d+)?)(?:[A-Z])?(?:(?:,| and| through) (\d+(?:\.\d+)?)(?:[A-Z])?)?(?:,? and (\d+(?:\.\d+)?)(?:[A-Z])?)?"
)


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def strip_syntax(text: str) -> str:
    text = re.sub(r"@[A-Za-z][\w:-]*", "@KEY", text)
    text = re.sub(r"https?://[^\s)]+", "URL", text)
    return re.sub(r"\]\([^)]*\.(?:png|pdf|jpg|svg)\)(\{[^}]*\})?", "](IMAGE)", text)


def value(token: str):
    try:
        return Decimal(token.replace(",", "").rstrip(".").rstrip("%"))
    except InvalidOperation:
        return None


def singular(kind: str) -> str:
    if kind == "Corollaries":
        return "Corollary"
    return kind.rstrip("s")


def structure(body: str):
    """Targets that structural references may point to; also checks that heading numbers run in order."""
    sections, problems, last = set(), [], [0, 0]
    for level, number in re.findall(r"^(##|###) (\d+(?:\.\d+)?)\.? ", body, re.M):
        parts = [int(v) for v in number.split(".")]
        want = [last[0] + 1] if level == "##" else [last[0], last[1] + 1]
        if parts != want:
            problems.append(f"heading {number} out of order")
        last = [parts[0], parts[1] if len(parts) > 1 else 0]
        sections.add(number)
    targets = {
        "Section": sections,
        "Lemma": set(re.findall(r"^\*\*Lemma (\d+)", body, re.M)),
        "Proposition": set(re.findall(r"^\*\*Proposition (\d+)", body, re.M)),
        "Theorem": set(re.findall(r"^\*\*Theorem (\d+)", body, re.M)),
        "Corollary": set(re.findall(r"^\*\*Corollary (\d+)", body, re.M)),
        "Figure": {str(i + 1) for i in range(len(re.findall(r"^!\[", body, re.M)))},
        "Table": {str(i + 1) for i in range(len(re.findall(r"^Table: ", body, re.M)))},
    }
    return targets, problems


def main() -> int:
    paper = (ROOT / "paper" / "PAPER.md").read_text()
    body = paper.split("\n## References")[0]
    end = body.index("\n---\n", 4) + 5
    body = "\n" * body[:end].count("\n") + body[end:]
    targets, problems = structure(body)
    claims = yaml.safe_load((ROOT / "claims.yaml").read_text())["claims"]
    unbound, total, tally = [], 0, {"computation": 0, "other": 0, "structure": 0}
    for lineno, line in enumerate(body.splitlines(), 1):
        clean = norm(strip_syntax(line))
        if not clean:
            continue
        covered, reported, structural = [], [], []
        for c in claims:
            p = norm(strip_syntax(c["passage"]))
            i = clean.find(p)
            while p and i >= 0:
                if c["kind"] in ("computation", "empirical"):
                    rep = str(c["evidence"]["reported"])
                    rep_val = value(rep)
                    reported.append((i, i + len(p), rep_val, rep))
                else:
                    covered.append((i, i + len(p)))
                i = clean.find(p, i + 1)
        head = re.match(r"#{2,3} (\d+(?:\.\d+)?)", clean)
        if head:
            structural.append(head.span(1))
        for m in STRUCT_RE.finditer(clean):
            kind = singular(m.group(1))
            for g in (2, 3, 4):
                if m.group(g):
                    structural.append(m.span(g))
                    if m.group(g) not in targets[kind]:
                        problems.append(f"line {lineno}: {kind} {m.group(g)} does not exist")
        tokens = [(m.start(), m.end(), m.group(0)) for m in DIGIT_RE.finditer(clean)]
        tokens += [(m.start(), m.end(), m.group(0)) for m in WORD_RE.finditer(clean)]
        for a, b, tok in tokens:
            total += 1
            v = value(tok) if any(ch.isdigit() for ch in tok) else None
            if any(lo <= a < hi for lo, hi in structural):
                tally["structure"] += 1
            elif v is not None and any(lo <= a and b <= hi + 1 and (v == r or tok in rep) for lo, hi, r, rep in reported):
                tally["computation"] += 1
            elif any(lo <= a and b <= hi + 1 for lo, hi in covered):
                tally["other"] += 1
            else:
                unbound.append((lineno, tok, clean[max(0, a - 70):b + 40]))
    for lineno, tok, ctx in unbound:
        print(f"UNBOUND line {lineno}: {tok!r} in ...{ctx}...")
    for text in problems:
        print("STRUCTURE:", text)
    print(f"{total} numeral tokens: {tally['computation']} reported by a computation, {tally['other']} inside "
          f"another claim, {tally['structure']} structural; {len(unbound)} unbound, {len(problems)} structural problems")
    return 1 if unbound or problems else 0


if __name__ == "__main__":
    sys.exit(main())
