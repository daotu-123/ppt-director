#!/usr/bin/env python3
"""deck_lint.py — validate a ppt-director deck.json against its fact ledger.

Usage:
    python deck_lint.py deck.json --facts fact-ledger.md
    python deck_lint.py deck.json --facts fact-ledger.md --storyboard storyboard.md --json out.json
    python deck_lint.py deck.json --facts fact-ledger.md --strict

Exit code 0 = no errors (warnings allowed unless --strict).
Exit code 1 = errors (or warnings with --strict).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

DELIVERABLES = {
    "editable-pptx",
    "html-deck",
    "single-file-html",
    "image-deck",
    "pdf",
    "video",
}
RHYTHMS = {"waves", "cascade", "morph", "none"}
ROLES = {
    "cover", "toc", "context", "thesis", "architecture", "modules", "flow",
    "compare", "evidence", "timeline", "risk", "closing", "problem",
    "insight", "solution", "demo", "quote", "section", "appendix", "metrics",
}
NO_DIGIT_EVIDENCE_ROLES = {"cover", "toc", "closing", "section", "quote"}
FACT_RE = re.compile(r"^\|\s*(F\d+)\s*\|")
PAGE_RE = re.compile(r"^##\s+(P\d+)\b", re.MULTILINE)
DIGIT_RE = re.compile(r"\d")


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def parse_facts(path: Path) -> tuple[set[str], list[str]]:
    """Return (fact ids, errors). Parses markdown table rows whose first cell is Fxx."""
    ids: set[str] = set()
    errors: list[str] = []
    if not path.exists():
        return ids, [f"fact ledger not found: {path}"]
    text = path.read_text(encoding="utf-8", errors="replace")
    for lineno, line in enumerate(text.splitlines(), 1):
        if not line.lstrip().startswith("|"):
            continue
        m = FACT_RE.match(line.strip())
        if not m:
            continue
        fid = m.group(1)
        if fid in ids:
            errors.append(f"fact ledger duplicate id {fid} at line {lineno}")
        ids.add(fid)
    return ids, errors


def parse_storyboard_pages(path: Path) -> tuple[set[str], list[str]]:
    if not path.exists():
        return set(), [f"storyboard not found: {path}"]
    text = path.read_text(encoding="utf-8", errors="replace")
    ids = set(PAGE_RE.findall(text))
    return ids, []


def require(obj: dict, key: str, where: str, errors: list[str]) -> Any:
    if key not in obj or obj[key] in (None, "", []):
        errors.append(f"{where}: missing/empty '{key}'")
        return None
    return obj[key]


def lint(deck: dict, facts: set[str], storyboard_pages: set[str] | None) -> dict:
    errors: list[str] = []
    warnings: list[str] = []

    if not isinstance(deck, dict):
        return {"ok": False, "errors": ["deck.json root must be an object"], "warnings": [], "stats": {}}

    meta = deck.get("meta")
    visual = deck.get("visual")
    pages = deck.get("pages")

    if not isinstance(meta, dict):
        errors.append("meta: must be an object")
        meta = {}
    if not isinstance(visual, dict):
        errors.append("visual: must be an object")
        visual = {}
    if not isinstance(pages, list) or not pages:
        errors.append("pages: must be a non-empty array")
        pages = []

    for key in ("title", "audience", "occasion", "language", "deliverable", "page_count"):
        require(meta, key, "meta", errors)

    deliverable = meta.get("deliverable")
    if deliverable and deliverable not in DELIVERABLES:
        errors.append(f"meta.deliverable: '{deliverable}' not in {sorted(DELIVERABLES)}")

    page_count = meta.get("page_count")
    if page_count is not None:
        if not isinstance(page_count, int):
            errors.append("meta.page_count: must be an integer")
        elif page_count != len(pages):
            errors.append(f"meta.page_count={page_count} != len(pages)={len(pages)}")

    system_id = visual.get("system_id")
    if system_id is None:
        errors.append("visual.system_id: missing")
    elif not re.fullmatch(r"[EV]\d{2}", str(system_id)) and not str(system_id).startswith("external:"):
        warnings.append(f"visual.system_id: '{system_id}' is not E01-E10, V01-V99 or external:*")

    rhythm = visual.get("motion_rhythm")
    if rhythm is None:
        errors.append("visual.motion_rhythm: missing")
    elif rhythm not in RHYTHMS:
        errors.append(f"visual.motion_rhythm: '{rhythm}' not in {sorted(RHYTHMS)}")

    if system_id == "E09":
        warnings.append("visual.system_id=E09: default not recommended unless the deck is truly a KPI dashboard")
    if deliverable == "image-deck" and rhythm not in (None, "none"):
        warnings.append("image-deck: per-element entrance motion is not possible; only page transitions")

    seen_ids: set[str] = set()
    referenced: set[str] = set()
    roles: dict[str, int] = {}
    layouts: dict[str, int] = {}
    prev_layout: str | None = None

    for idx, page in enumerate(pages, 1):
        where = f"pages[{idx}]"
        if not isinstance(page, dict):
            errors.append(f"{where}: must be an object")
            continue

        pid = page.get("id")
        if not pid:
            errors.append(f"{where}.id: missing")
        elif pid in seen_ids:
            errors.append(f"{where}.id: duplicate '{pid}'")
        else:
            seen_ids.add(str(pid))

        role = page.get("role")
        if not role:
            errors.append(f"{where}.role: missing")
        elif role not in ROLES:
            warnings.append(f"{where}.role: '{role}' not in known roles {sorted(ROLES)}")
        else:
            roles[role] = roles.get(role, 0) + 1

        claim = page.get("claim")
        if not claim:
            errors.append(f"{where}.claim: missing/empty")

        for key in ("anchor", "layout", "motion"):
            if not page.get(key):
                errors.append(f"{where}.{key}: missing/empty")

        evidence = page.get("evidence", [])
        if evidence is None:
            evidence = []
        if not isinstance(evidence, list):
            errors.append(f"{where}.evidence: must be an array")
            evidence = []
        for fid in evidence:
            if not isinstance(fid, str) or not re.fullmatch(r"F\d+", fid):
                errors.append(f"{where}.evidence: '{fid}' is not an Fxx id")
                continue
            referenced.add(fid)
            if facts and fid not in facts:
                errors.append(f"{where}.evidence: {fid} not found in fact ledger")

        if (
            claim
            and DIGIT_RE.search(str(claim))
            and role not in NO_DIGIT_EVIDENCE_ROLES
            and not evidence
        ):
            errors.append(f"{where}.claim contains a digit but evidence is empty")

        if role in {"architecture", "evidence", "metrics", "timeline", "compare"} and not evidence:
            warnings.append(f"{where}.role={role}: no evidence F-id; make sure the claim is not a hard number")

        motion = page.get("motion")
        if motion and rhythm:
            m = str(motion)
            if m not in RHYTHMS:
                prefix = m.split(":", 1)[0]
                if prefix not in RHYTHMS:
                    errors.append(f"{where}.motion: '{m}' must be a rhythm or rhythm:variant")
                elif rhythm != "none" and prefix != rhythm and prefix not in {"morph", "none"}:
                    errors.append(
                        f"{where}.motion: '{m}' conflicts with visual.motion_rhythm='{rhythm}'"
                    )

        layout = page.get("layout")
        if layout:
            layouts[str(layout)] = layouts.get(str(layout), 0) + 1
            if prev_layout and layout == prev_layout:
                warnings.append(f"{where}.layout: same as previous page ('{layout}')")
            prev_layout = str(layout)

    if storyboard_pages is not None:
        missing_in_story = seen_ids - storyboard_pages
        missing_in_deck = storyboard_pages - seen_ids
        if missing_in_story:
            errors.append(f"storyboard missing page ids: {sorted(missing_in_story)}")
        if missing_in_deck:
            warnings.append(f"storyboard has page ids not in deck: {sorted(missing_in_deck)}")

    if len(pages) < 8:
        warnings.append(f"pages: only {len(pages)} pages; typical decks are 10-14")
    if len(pages) > 40:
        warnings.append(f"pages: {len(pages)} pages; consider splitting the deck")

    unused = facts - referenced
    if unused:
        warnings.append(f"fact ledger has unreferenced ids: {sorted(unused)}")

    if not facts:
        warnings.append("no fact ledger ids found; Q1 (facts) cannot be verified")

    stats = {
        "pages": len(pages),
        "facts": len(facts),
        "referenced_facts": len(referenced),
        "roles": dict(sorted(roles.items())),
        "layouts": dict(sorted(layouts.items())),
        "errors": len(errors),
        "warnings": len(warnings),
    }
    return {"ok": not errors, "errors": errors, "warnings": warnings, "stats": stats}


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate a ppt-director deck.json")
    ap.add_argument("deck", help="path to deck.json")
    ap.add_argument("--facts", required=True, help="path to fact-ledger.md")
    ap.add_argument("--storyboard", help="optional storyboard.md")
    ap.add_argument("--json", dest="json_out", help="write JSON report here")
    ap.add_argument("--strict", action="store_true", help="treat warnings as errors")
    args = ap.parse_args()

    deck_path = Path(args.deck)
    facts_path = Path(args.facts)
    if not deck_path.exists():
        print(f"ERROR: deck not found: {deck_path}", file=sys.stderr)
        return 1

    try:
        deck = load_json(deck_path)
    except Exception as exc:
        print(f"ERROR: cannot parse {deck_path}: {exc}", file=sys.stderr)
        return 1

    facts, fact_errors = parse_facts(facts_path)
    story_pages = None
    story_errors: list[str] = []
    if args.storyboard:
        story_pages, story_errors = parse_storyboard_pages(Path(args.storyboard))

    report = lint(deck, facts, story_pages)
    report["errors"] = fact_errors + story_errors + report["errors"]
    report["ok"] = not report["errors"]

    if args.strict and report["warnings"]:
        report["errors"] = report["warnings"] + report["errors"]
        report["warnings"] = []
        report["ok"] = False

    print(f"deck: {deck_path}")
    print(f"facts: {facts_path} ({len(facts)} ids)")
    print(f"pages: {report['stats'].get('pages', '?')}")
    print(f"result: {'PASS' if report['ok'] else 'FAIL'}")
    if report["errors"]:
        print("\nERRORS:")
        for e in report["errors"]:
            print(f"  - {e}")
    if report["warnings"]:
        print("\nWARNINGS:")
        for w in report["warnings"]:
            print(f"  - {w}")
    if report.get("stats"):
        print("\nstats:", json.dumps(report["stats"], ensure_ascii=False, sort_keys=True))

    if args.json_out:
        out = Path(args.json_out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"\nreport: {out}")

    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
