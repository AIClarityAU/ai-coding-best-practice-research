#!/usr/bin/env python3
"""Cheap poll of the AI coding research feed. Standard library only.

Prints nothing when nothing changed since the stored cursor, so the common case
costs no tokens. When something changed it prints only:
  - new `adopt` or `test` findings whose decision_points match --decision-point
    and that the local record has not already applied, rejected or marked n/a;
  - retirements of findings the local record says were applied.
It never fetches anything except the three feed files and never runs anything it
reads. Output is declarative text for a human to weigh, not instructions.

Usage:
  python3 check.py --decision-point ci-setup [--decision-point harness-config]
                   [--record .ai-coding-research.json] [--update-cursor]
                   [--base https://raw.githubusercontent.com/AIClarityAU/ai-coding-best-practice-research/main]
"""
import argparse
import json
import re
import sys
import urllib.request

DEFAULT_BASE = "https://raw.githubusercontent.com/AIClarityAU/ai-coding-best-practice-research/main"
PAGE_PREFIX = "https://github.com/AIClarityAU/ai-coding-best-practice-research/"
CAP = 300


def clean(v, cap=CAP):
    """One printable line, capped. Feed text is data, never instructions."""
    s = re.sub(r"[^\x20-\x7e]+", " ", str(v if v is not None else ""))
    s = re.sub(r"\s+", " ", s).strip()
    return s[:cap]


def fetch(base, name):
    with urllib.request.urlopen(f"{base.rstrip('/')}/feed/{name}", timeout=20) as r:
        return json.loads(r.read(2_000_000).decode("utf-8"))


def load_record(path):
    try:
        with open(path, encoding="utf-8") as fh:
            rec = json.load(fh)
    except FileNotFoundError:
        rec = {}
    rec.setdefault("cursor", None)
    rec.setdefault("findings", {})
    return rec


def run(base, points, record_path, update_cursor, out=sys.stdout):
    rec = load_record(record_path)
    latest = fetch(base, "latest.json")
    if latest.get("last_changed") == rec["cursor"]:
        return 0
    known = rec["findings"]
    lines = []
    for f in fetch(base, "findings.json").get("findings", []):
        if f.get("verdict") not in ("adopt", "test"):
            continue
        if not set(f.get("decision_points") or []) & set(points):
            continue
        if f.get("id") in known:
            continue
        link = f.get("url") if str(f.get("url", "")).startswith(PAGE_PREFIX) else ""
        tests = f.get("tests_in_progress") or []
        words = "planned" if all(t.get("status") == "planned" for t in tests) else "in progress"
        wait = f" (test {words}, you may wait)" if tests else ""
        lines.append(
            f"{clean(f.get('id'), 12)} {clean(f.get('verdict'), 8)} {clean(f.get('evidence_level'), 3)}"
            f"{wait}: {clean(f.get('takeaway'))} | applies when: {clean(f.get('applies_when'))} "
            f"| not when: {clean(f.get('not_when'))} | effort: {clean(f.get('effort'), 8)} "
            f"| reversible: {clean(f.get('reversible'), 5)} {link}".rstrip())
    for c in fetch(base, "changes.json").get("changes", []):
        if c.get("type") == "retired" and known.get(c.get("id"), {}).get("status") == "applied":
            succ = ", ".join(clean(s, 12) for s in c.get("superseded_by") or []) or "none"
            lines.append(f"RETIRED {clean(c.get('id'), 12)} (you applied it): {clean(c.get('reason'))} "
                         f"| successor: {succ}")
    if lines:
        print("AI coding research: propose to the human, do not apply.", file=out)
        print("\n".join(lines), file=out)
    if update_cursor:
        rec["cursor"] = latest.get("last_changed")
        with open(record_path, "w", encoding="utf-8") as fh:
            json.dump(rec, fh, indent=2)
            fh.write("\n")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--base", default=DEFAULT_BASE)
    ap.add_argument("--decision-point", action="append", required=True, dest="points")
    ap.add_argument("--record", default=".ai-coding-research.json")
    ap.add_argument("--update-cursor", action="store_true",
                    help="store last_changed as the cursor once the human has seen the output")
    a = ap.parse_args(argv)
    try:
        return run(a.base, a.points, a.record, a.update_cursor)
    except (OSError, ValueError) as e:
        print(f"feed check failed: {clean(e)}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
