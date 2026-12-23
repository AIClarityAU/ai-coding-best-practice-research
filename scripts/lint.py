#!/usr/bin/env python3
"""Lint for the evidence wiki. Standard library only, no network.

Every rule has a code. tests/test_lint.py ships one failing fixture per code and
asserts the lint reports exactly that code, so a rule that never fires is caught.

Usage:
  python3 scripts/lint.py [--root DIR] [--release] [--today YYYY-MM-DD]
                          [--pr-author LOGIN --changed-file PATH ...]
                          [--cache DIR]
Env: AICR_DENYLIST = path to a private file of terms (one per line) that must
never appear in the repo. The file lives outside the repo.
"""
import argparse
import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate  # noqa: E402
from common import (DIRECTIONS, EFFORTS, EXP_STATUSES, LEVELS, STATUSES, VERDICTS,  # noqa: E402
                    adopt_allowed, computed_level, fm_list, level_index, load_repo, norm_ws)

FINDING_REQUIRED = [
    "id", "title", "takeaway", "topic", "status", "verdict", "evidence_level", "direction",
    "practical_value", "first_published", "last_verified", "review_by", "sources",
    "independent_sources", "vendor_only", "tool_vendors", "supersedes", "superseded_by", "retired_reason",
    "vocabulary_version", "decision_points", "applies_when", "not_when", "prerequisites",
    "effort", "reversible"]
LADDER_FIELDS = ["replicated", "controlled", "public_harness", "disclosed_methodology"]
APPLIC_FIELDS = ["decision_points", "applies_when", "not_when", "prerequisites", "effort", "reversible"]
SOURCE_REQUIRED = ["id", "url", "archive_url", "content_hash", "fetched", "type",
                   "independence", "origin_study", "published", "author_org"]
# No type requires peer review or journal publication. A blog post, vendor report or
# engineering write-up with a disclosed method and real data earns the ladder level
# its method earns (METHODOLOGY.md section 3).
SOURCE_TYPES = ["paper", "preprint", "blog", "vendor-report", "survey", "harness-results", "dataset", "docs"]
CLAIM_REQUIRED = ["finding", "claim", "source", "quote", "locator", "url", "archive_url",
                  "content_hash", "fetched", "checks"]
CHECKS = ["quote_found", "link_live", "supports_claim"]
EXP_REQUIRED = ["id", "finding", "run_by", "status", "started", "expected_completion", "success_criteria"]
FEED_CAPS = {"title": 120, "takeaway": 240, "applies_when": 300, "not_when": 300, "retired_reason": 300}
PREREQ_CAP = 120
QUOTE_WORDS = 50
RELATION_CAP = 5
DISCLAIMER_HEADS = ["General information only.", "Produced by AI.", "Check the source.", "No warranty.",
                    "Limitation of liability.", "Automated use.", "Third parties.",
                    "Statements about products and organisations.", "Corrections and right of reply.",
                    "Experiments.", "Licence.", "Changes and governing law."]
CONTENT_SCAN = ["findings", "briefs", "topics", "experiments", "reviews", "sources", "ontology",
                "log", "feed", "docs", "skills"]
CONTENT_FILES = ["README.md", "llms.txt", "FOR-AGENTS.md", "METHODOLOGY.md", "DISCLAIMER.md",
                 "RETIRED.md", "CITATION.cff"]
CMD_PATTERNS = [r"```", r"^\s*\$ ", r"\b(pip3?|npm|npx|yarn|pnpm|brew|apt|apt-get|gem|cargo|go) +(install|add|get)\b",
                r"\b(curl|wget|sudo|chmod|chown|eval|ssh|scp)\b", r"\brm +-", r"\bgit +(clone|pull|push)\b",
                r"\bsh +-c\b", r"\|\s*(sh|bash)\b"]
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z0-9.-]+")
PATH_LEAK = re.compile(r"(/home/[A-Za-z0-9_.-]+|/Users/[A-Za-z0-9_.-]+|~/\.[A-Za-z]+|C:\\Users\\|/mnt/[a-z]/)")
URL = re.compile(r"https?://[^\s)>\]\"'`]+")
REVIEW_NAME = re.compile(r"^reviews/\d{4}-W(0[1-9]|[1-4]\d|5[0-3])-gpt\.md$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
HASH = re.compile(r"^sha256:[0-9a-f]{64}$")


class Linter:
    def __init__(self, root, today, release, disabled, denylist, reviewer_accounts,
                 pr_author, changed_files, cache_dir, feed_cap):
        self.root, self.today, self.release = Path(root), today, release
        self.disabled, self.denylist = set(disabled), [t.lower() for t in denylist if t.strip()]
        self.reviewer_accounts = {a.lower() for a in reviewer_accounts}
        self.pr_author, self.changed_files = pr_author, changed_files
        self.cache_dir, self.feed_cap = cache_dir, feed_cap
        self.issues = []

    def check_style(self, item):
        if item.get("style") == "frontmatter":
            self.err("FM-RENDERED", item["path"], "metadata is bare YAML frontmatter, which GitHub renders as a "
                     "large table; wrap it in the collapsed <details><summary>Metadata</summary> block")

    def err(self, code, path, msg, severity="error"):
        if code not in self.disabled:
            self.issues.append((severity, code, path, msg))

    def enabled(self, code):
        return code not in self.disabled

    # ---------------------------------------------------------------- run
    def run(self):
        r = self.repo = load_repo(self.root)
        self.src = {s.get("id"): s for s in r["sources"]}
        self.fids = {f["fm"].get("id") for f in r["findings"] if not f["error"]}
        self.xids = {e["fm"].get("id") for e in r["experiments"] if not e["error"]}
        self.vocab = r["vocab"]
        self.check_vocab()
        self.check_sources()
        for f in r["findings"]:
            self.check_finding(f)
        self.check_supersede_symmetry()
        self.check_claims()
        for b in r["briefs"]:
            self.check_brief(b)
        for e in r["experiments"]:
            self.check_experiment(e)
        self.check_runlog_and_corrections()
        self.check_leaks()
        self.check_links()
        self.check_feed_size()
        self.check_disclaimer()
        self.check_reviewer_path()
        self.check_generated()
        return self.issues

    # ---------------------------------------------------------- vocabulary
    def check_vocab(self):
        r, v = self.repo, self.vocab
        if r["vocab_error"]:
            self.err("PARSE", "ontology/vocabulary.yml", r["vocab_error"])
            return
        rel = fm_list(v.get("relations"))
        if len(rel) > RELATION_CAP:
            self.err("VOCAB-RELCAP", "ontology/vocabulary.yml",
                     f"{len(rel)} relations; the cap is {RELATION_CAP}")
        if not isinstance(v.get("version"), int):
            self.err("VOCAB-VERSION", "ontology/vocabulary.yml", "version must be an integer")
        for k in ("decision_points", "topics", "entity_types"):
            if not fm_list(v.get(k)):
                self.err("VOCAB-VERSION", "ontology/vocabulary.yml", f"missing list: {k}")

    # ------------------------------------------------------------- sources
    def check_sources(self):
        r = self.repo
        for n, m in r["sources_errors"] + r["claims_errors"]:
            self.err("PARSE", "sources", f"line {n}: {m}")
        seen = set()
        for s in r["sources"]:
            sid = s.get("id")
            miss = [k for k in SOURCE_REQUIRED if k not in s or s[k] in (None, "")]
            if miss or not re.fullmatch(r"S-\d{4}", str(sid)):
                self.err("SRC-FIELDS", "sources/sources.jsonl", f"{sid}: missing/bad {miss or 'id'}")
            if s.get("independence") not in ("independent", "vendor-run"):
                self.err("SRC-FIELDS", "sources/sources.jsonl", f"{sid}: independence must be independent|vendor-run")
            if s.get("type") and s["type"] not in SOURCE_TYPES:
                self.err("SRC-FIELDS", "sources/sources.jsonl", f"{sid}: type must be one of {SOURCE_TYPES}")
            if s.get("content_hash") and not HASH.match(str(s["content_hash"])):
                self.err("SRC-FIELDS", "sources/sources.jsonl", f"{sid}: content_hash must be sha256:<64 hex>")
            for k in ("url", "archive_url"):
                if s.get(k) and not str(s[k]).startswith("https://"):
                    self.err("SRC-FIELDS", "sources/sources.jsonl", f"{sid}: {k} must be https")
            if sid in seen:
                self.err("ID-MISMATCH", "sources/sources.jsonl", f"duplicate source id {sid}")
            seen.add(sid)

    # ------------------------------------------------------------ findings
    def check_finding(self, f):
        p, fm = f["path"], f["fm"]
        if f["error"]:
            self.err("PARSE", p, f["error"])
            return
        self.check_style(f)
        miss = [k for k in FINDING_REQUIRED if k not in fm]
        ladder_miss = [k for k in LADDER_FIELDS if not isinstance(fm.get(k), bool)]
        applic_miss = [k for k in APPLIC_FIELDS if k not in fm or fm[k] in (None, "", [])
                       and k != "prerequisites"]
        base_miss = [k for k in miss if k not in APPLIC_FIELDS]
        if base_miss:
            self.err("FM-MISSING", p, f"missing frontmatter: {base_miss}")
        if ladder_miss:
            self.err("LADDER-FIELDS", p, f"evidence-ladder fields missing or not boolean: {ladder_miss}")
        if applic_miss:
            self.err("APPLIC-MISSING", p, f"applicability fields missing or empty: {applic_miss}")
        enums = [("verdict", VERDICTS), ("evidence_level", LEVELS), ("direction", DIRECTIONS),
                 ("status", STATUSES), ("effort", EFFORTS)]
        for k, allowed in enums:
            if k in fm and fm[k] not in allowed:
                self.err("FM-ENUM", p, f"{k}={fm[k]!r} not in {allowed}")
        pv = fm.get("practical_value")
        if "practical_value" in fm and not (isinstance(pv, int) and not isinstance(pv, bool) and 1 <= pv <= 5):
            self.err("FM-ENUM", p, "practical_value must be an integer 1-5")
        if "reversible" in fm and not isinstance(fm["reversible"], bool):
            self.err("FM-ENUM", p, "reversible must be true or false")
        for k in ("first_published", "last_verified", "review_by"):
            if k in fm and not DATE.match(str(fm[k])):
                self.err("FM-ENUM", p, f"{k} must be YYYY-MM-DD")
        if "topic" in fm and fm["topic"] not in fm_list(self.vocab.get("topics")):
            self.err("FM-ENUM", p, f"topic {fm['topic']!r} not in vocabulary topics")
        vv = fm.get("vocabulary_version")
        if vv is not None and isinstance(self.vocab.get("version"), int) and (
                not isinstance(vv, int) or vv > self.vocab["version"]):
            self.err("VOCAB-VERSION", p, f"vocabulary_version {vv!r} is ahead of vocabulary {self.vocab['version']}")
        m = re.match(r"^(F-\d{4})-[a-z0-9-]+\.md$", f["name"])
        if not m or m.group(1) != fm.get("id"):
            self.err("ID-MISMATCH", p, "filename id and frontmatter id differ or filename malformed")
        ids = [x["fm"].get("id") for x in self.repo["findings"] if not x["error"]]
        if ids.count(fm.get("id")) > 1:
            self.err("ID-MISMATCH", p, f"duplicate id {fm.get('id')}")
        # sources
        srcs = fm_list(fm.get("sources"))
        if not srcs or any(s not in self.src for s in srcs):
            self.err("SRC-UNRESOLVED", p, f"sources empty or not all in sources.jsonl: {srcs}")
        # independence arithmetic
        known = [self.src[s] for s in srcs if s in self.src]
        if known and "independent_sources" in fm:
            groups = {s.get("origin_study") for s in known if s.get("independence") == "independent"}
            if fm["independent_sources"] != len(groups):
                self.err("INDEP-COUNT", p, f"independent_sources={fm['independent_sources']} but "
                         f"distinct independent studies={len(groups)} (articles on one study count once)")
            if fm.get("vendor_only") is not (len(groups) == 0):
                self.err("INDEP-COUNT", p, "vendor_only must be true exactly when no independent source exists")
        # vendor-run label: evidence produced by the vendor of the tool assessed
        self.check_vendor_run(p, fm, known)
        # ladder
        if not miss and not ladder_miss and fm.get("evidence_level") in LEVELS:
            comp = computed_level(fm)
            if fm["evidence_level"] != comp:
                self.err("LADDER-COMPUTED", p, f"evidence_level {fm['evidence_level']} but fields compute {comp}")
            if fm.get("verdict") == "adopt" and not adopt_allowed(fm):
                self.err("LADDER-ADOPT", p, "adopt needs E4+, or E3 with two independent sources")
        elif fm.get("verdict") == "adopt" and fm.get("evidence_level") in LEVELS and not adopt_allowed(fm):
            self.err("LADDER-ADOPT", p, "adopt needs E4+, or E3 with two independent sources")
        # retirement
        if fm.get("status") == "retired":
            if not fm.get("retired_reason"):
                self.err("RET-NOREASON", p, "retired finding has no retired_reason")
            sb = fm_list(fm.get("superseded_by"))
            if not sb:
                self.err("RET-NOSUCC", p, "retired finding needs superseded_by ids or the value 'none'")
            if not fm.get("retired_on"):
                self.err("FM-MISSING", p, "retired finding needs retired_on")
        # decision points
        dps = fm_list(fm.get("decision_points"))
        allowed_dp = set(fm_list(self.vocab.get("decision_points")))
        if any(d not in allowed_dp for d in dps):
            self.err("APPLIC-DP", p, f"decision_points outside the closed list: {[d for d in dps if d not in allowed_dp]}")
        # feed fields
        self.check_feed_fields(p, fm)
        # body
        body = re.sub(re.escape(generate.BANNER_BEGIN) + r".*?" + re.escape(generate.BANNER_END),
                      "", f["body"], flags=re.S)
        self.check_refs(p, f["text"])
        if fm.get("evidence_level") in LEVELS and level_index(fm["evidence_level"]) < 5 \
                and re.search(r"\bproven\b", body, re.I):
            self.err("PROVEN", p, "'proven' is not used below E5")
        for line in body.splitlines():
            if re.search(r"(\d%|\d\s*x\b|\bn\s*=\s*\d)", line) and not re.search(r"S-\d{4}|unverified", line, re.I):
                self.err("NUM-UNCITED", p, f"figure without source id or 'unverified': {line.strip()[:80]}")
        if fm.get("corrected_by_error") is True or fm.get("retired_for_error") is True:
            corr = self.root / "log" / "corrections.md"
            if not corr.exists() or fm.get("id") not in corr.read_text(encoding="utf-8"):
                self.err("CORR-MISSING", p, "retirement for our own error needs a line in log/corrections.md")
        claims = [c for c in self.repo["claims"] if c.get("finding") == fm.get("id")]
        if fm.get("status") != "retired" and not claims:
            self.err("CLAIM-NONE", p, "current finding has no claim records")
        if fm.get("verdict") in ("adopt", "test") and any(c.get("unverified") is True for c in claims):
            self.err("CLAIM-UNVERIFIED-VERDICT", p, "unverified claims cannot support a verdict above watch")
        for c in claims:
            if c.get("source") not in srcs:
                self.err("CLAIM-FIELDS", p, f"claim cites {c.get('source')} which is not in the finding's sources")
            if norm_ws(c.get("claim")) and norm_ws(c.get("claim")) not in norm_ws(body):
                self.err("CLAIM-NOT-ON-PAGE", p, f"claim text not found on page: {str(c.get('claim'))[:60]}")

    def check_vendor_run(self, p, fm, known):
        vendors = [str(v).lower() for v in fm_list(fm.get("tool_vendors")) if str(v).strip()]
        if fm.get("topic") == "tools" and not vendors:
            self.err("VENDOR-RUN", p, "a tools finding must name the vendor(s) of the tool assessed in tool_vendors")
        for s in known:
            org = str(s.get("author_org") or "").lower()
            if any(v in org for v in vendors) and s.get("independence") != "vendor-run":
                self.err("VENDOR-RUN", p, f"{s.get('id')} was produced by {s.get('author_org')}, a vendor of the "
                         "tool assessed; label it independence: vendor-run")

    def check_feed_fields(self, p, fm):
        texts = [(k, fm.get(k)) for k in FEED_CAPS]
        texts += [("prerequisites", x) for x in fm_list(fm.get("prerequisites"))]
        for k, v in texts:
            if not isinstance(v, str):
                continue
            cap = PREREQ_CAP if k == "prerequisites" else FEED_CAPS[k]
            if len(v) > cap:
                self.err("FEED-LEN", p, f"{k} is {len(v)} chars; cap {cap}")
            if re.search(r"://|\bwww\.", v):
                self.err("FEED-URL", p, f"{k} contains a URL; feed fields carry no links")
            if any(re.search(c, v, re.I | re.M) for c in CMD_PATTERNS):
                self.err("FEED-CMD", p, f"{k} contains a command, install line or code block")

    def check_refs(self, p, text):
        for fid in set(re.findall(r"\bF-\d{4}\b", text)):
            if fid not in self.fids:
                self.err("REF-DANGLING", p, f"unknown finding id {fid}")
        for sid in set(re.findall(r"\bS-\d{4}\b", text)):
            if sid not in self.src:
                self.err("REF-DANGLING", p, f"unknown source id {sid}")
        for xid in set(re.findall(r"\bX-\d{4}\b", text)):
            if xid not in self.xids:
                self.err("REF-DANGLING", p, f"unknown experiment id {xid}")

    def check_supersede_symmetry(self):
        byid = {f["fm"].get("id"): f["fm"] for f in self.repo["findings"] if not f["error"]}
        for fid, fm in byid.items():
            for succ in fm_list(fm.get("superseded_by")):
                if succ != "none" and succ in byid and fid not in fm_list(byid[succ].get("supersedes")):
                    self.err("SUP-ASYM", f"findings/{fid}", f"{fid} says superseded_by {succ} but {succ} does not list it in supersedes")
            for old in fm_list(fm.get("supersedes")):
                if old in byid and fid not in fm_list(byid[old].get("superseded_by")):
                    self.err("SUP-ASYM", f"findings/{fid}", f"{fid} supersedes {old} but {old} does not list it in superseded_by")
                if old not in byid:
                    self.err("REF-DANGLING", f"findings/{fid}", f"supersedes unknown {old}")
            for succ in fm_list(fm.get("superseded_by")):
                if succ != "none" and succ not in byid:
                    self.err("REF-DANGLING", f"findings/{fid}", f"superseded_by unknown {succ}")

    # -------------------------------------------------------------- claims
    def check_claims(self):
        for c in self.repo["claims"]:
            where = f"sources/claims.jsonl:{c.get('finding')}/{c.get('source')}"
            if c.get("unverified") is True:
                if "unverified" not in str(c.get("claim", "")).lower():
                    self.err("CLAIM-FIELDS", where, "an unverified claim must say 'unverified' in its own sentence")
                continue
            miss = [k for k in CLAIM_REQUIRED if c.get(k) in (None, "", {})]
            if miss:
                self.err("CLAIM-FIELDS", where, f"claim missing {miss}")
            if c.get("finding") not in self.fids:
                self.err("REF-DANGLING", where, f"claim for unknown finding {c.get('finding')}")
            if c.get("source") not in self.src:
                self.err("REF-DANGLING", where, f"claim cites unknown source {c.get('source')}")
            q = str(c.get("quote") or "")
            if len(q.split()) > QUOTE_WORDS:
                self.err("CLAIM-QUOTE-LONG", where, f"quote is {len(q.split())} words; cap {QUOTE_WORDS}")
            chk = c.get("checks") or {}
            if not isinstance(chk, dict) or any(chk.get(k) != "pass" for k in CHECKS):
                self.err("CLAIM-CHECKS", where, f"all of {CHECKS} must be 'pass'")
            for k in ("url", "archive_url"):
                if c.get(k) and not str(c[k]).startswith("https://"):
                    self.err("CLAIM-FIELDS", where, f"{k} must be https")
            if c.get("content_hash") and not HASH.match(str(c["content_hash"])):
                self.err("CLAIM-FIELDS", where, "content_hash must be sha256:<64 hex>")
            s = self.src.get(c.get("source"))
            if s and s.get("content_hash") != c.get("content_hash"):
                self.err("CLAIM-FIELDS", where, "claim content_hash differs from its source record")
            self.check_layer1(c, where)

    def check_layer1(self, c, where):
        """Layer 1: the quote is in the cached fetched text whose hash is recorded."""
        if not self.cache_dir or not HASH.match(str(c.get("content_hash") or "")):
            return
        h = c["content_hash"].split(":", 1)[1]
        p = Path(self.cache_dir) / f"{h}.txt"
        if not p.exists():
            self.err("CLAIM-CACHE-MISSING", where, "fetched text not in the private cache")
            return
        data = p.read_bytes()
        if hashlib.sha256(data).hexdigest() != h:
            self.err("CLAIM-HASH", where, "cached text does not match the recorded content_hash")
        elif norm_ws(c.get("quote")) not in norm_ws(data.decode("utf-8", "replace")):
            self.err("CLAIM-QUOTE-NOT-FOUND", where, "quote does not appear in the fetched text")

    # --------------------------------------------------- briefs, experiments
    def check_brief(self, b):
        p = b["path"]
        if b["error"]:
            self.err("BRIEF-FM", p, b["error"])
            return
        self.check_style(b)
        if not re.fullmatch(r"\d{4}-W\d{2}\.md", b["name"]):
            self.err("BRIEF-FM", p, "brief filename must be YYYY-Www.md")
        fl = fm_list(b["fm"].get("findings"))
        if "findings" not in b["fm"] or "date" not in b["fm"]:
            self.err("BRIEF-FM", p, "brief frontmatter needs date and findings")
        if len(fl) > 5:
            self.err("BRIEF-MAX", p, f"{len(fl)} findings; a brief carries at most 5")
        if "DISCLAIMER.md" not in b["text"]:
            self.err("BRIEF-NOTICE", p, "brief lacks the disclaimer notice linking DISCLAIMER.md")
        self.check_refs(p, b["text"])

    def check_experiment(self, e):
        p, fm = e["path"], e["fm"]
        if e["error"]:
            self.err("EXP-FIELDS", p, e["error"])
            return
        self.check_style(e)
        miss = [k for k in EXP_REQUIRED if fm.get(k) in (None, "")]
        if miss:
            self.err("EXP-FIELDS", p, f"missing {miss}")
        if fm.get("status") not in EXP_STATUSES:
            self.err("EXP-FIELDS", p, f"status must be one of {EXP_STATUSES}")
        for k in ("started", "expected_completion"):
            if fm.get(k) and not DATE.match(str(fm[k])):
                self.err("EXP-FIELDS", p, f"{k} must be YYYY-MM-DD")
        if fm.get("status") == "completed" and not fm.get("result"):
            self.err("EXP-FIELDS", p, "completed test needs a result")
        rb = str(fm.get("run_by") or "")
        if rb and rb != "maintainers" and "http" not in rb:
            self.err("EXP-RUNBY", p, "run_by is 'maintainers' or the external party with a link")
        fid = fm.get("finding")
        if fid not in self.fids:
            self.err("EXP-FINDING", p, f"finding {fid} does not exist")
        if fm.get("status") in ("planned", "running") and DATE.match(str(fm.get("expected_completion") or "")):
            if self.today > dt.date.fromisoformat(fm["expected_completion"]) + dt.timedelta(days=14):
                self.err("EXP-OVERDUE", p, "more than 14 days past expected_completion with no update")
        if fm.get("status") == "completed":
            f = next((x for x in self.repo["findings"] if not x["error"] and x["fm"].get("id") == fid), None)
            if f and not any(fm.get("id") in str(a) for a in fm_list(f["fm"].get("amendments"))):
                self.err("EXP-NOAMEND", p, "a completed test must amend its finding (amendments entry naming the test id)")
        self.check_refs(p, e["text"])

    def check_runlog_and_corrections(self):
        for n in self.repo["runlog_bad"]:
            self.err("RUNLOG-FORMAT", "log/run-log.md",
                     f"line {n}: entries read '- YYYY-MM-DD | run|null | text'")

    # ---------------------------------------------------------- leak scan
    def scan_files(self):
        out = []
        for d in CONTENT_SCAN:
            base = self.root / d
            if base.exists():
                out += [p for p in sorted(base.rglob("*")) if p.is_file()]
        out += [self.root / n for n in CONTENT_FILES if (self.root / n).exists()]
        return out

    def check_leaks(self):
        for p in self.scan_files():
            try:
                text = p.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            rel = p.relative_to(self.root).as_posix()
            if rel.endswith("/REVIEWER-PROMPT.md"):
                continue  # published verbatim on purpose
            if PATH_LEAK.search(text):
                self.err("LEAK-PATH", rel, "local filesystem path in published content")
            if EMAIL.search(text):
                self.err("LEAK-EMAIL", rel, "email address in published content")
            low = text.lower()
            for term in self.denylist:
                if term in low:
                    self.err("LEAK-TERM", rel, "contains a term on the private denylist")

    # ---------------------------------------------------------------- links
    def check_links(self):
        allowed = set()
        for s in self.repo["sources"]:
            allowed |= {s.get("url"), s.get("archive_url")}
        for c in self.repo["claims"]:
            allowed |= {c.get("url"), c.get("archive_url")}
        own = f"https://github.com/{generate.REPO_SLUG}"
        pages = [(f["path"], f["body"]) for f in self.repo["findings"] if not f["error"]]
        pages += [(b["path"], b["body"]) for b in self.repo["briefs"] if not b["error"]]
        for path, body in pages:
            for u in set(URL.findall(body)):
                u = u.rstrip(".,;:")
                if u in allowed or u.startswith(own):
                    continue
                if any(a and (u.split("#")[0] == a.split("#")[0]) for a in allowed):
                    continue
                self.err("LINK-NO-ARCHIVE", path, f"link not backed by a source record with an archive copy: {u[:80]}")

    def check_feed_size(self):
        m = generate.Model(self.root)
        sel = [i for i in generate.findings_json(m)["findings"] if i["verdict"] in ("adopt", "test")]
        size = len(json.dumps(sel, ensure_ascii=False).encode())
        if size > self.feed_cap:
            self.err("FEED-SIZE", "feed/findings.json", f"adopt+test entries are {size} bytes; cap {self.feed_cap}")

    def check_disclaimer(self):
        p = self.root / "DISCLAIMER.md"
        if not p.exists():
            self.err("DISC-MISSING", "DISCLAIMER.md", "DISCLAIMER.md is missing")
            return
        text = p.read_text(encoding="utf-8")
        gone = [h for h in DISCLAIMER_HEADS if h not in text]
        if gone:
            self.err("DISC-MISSING", "DISCLAIMER.md", f"sections missing: {gone}")
        if "[[FOUNDER:" in text:
            self.err("DISC-PLACEHOLDER", "DISCLAIMER.md", "unfilled [[FOUNDER: ...]] placeholder",
                     "error" if self.release else "warning")

    def check_reviewer_path(self):
        if not self.pr_author:
            return
        if self.pr_author.lower() not in self.reviewer_accounts:
            return
        files = list(self.changed_files or [])
        bad = [f for f in files if not REVIEW_NAME.match(f)]
        if bad or len(files) != 1:
            self.err("REV-PATH", "pull request",
                     f"reviewer account may add exactly one reviews/<year>-W<week>-gpt.md; "
                     f"got {len(files)} file(s), disallowed: {bad}")

    def check_generated(self):
        try:
            want = generate.generate(self.root)
        except Exception as e:  # malformed inputs are reported by the other rules
            self.err("GEN-STALE", "scripts/generate.py", f"generator failed: {e}")
            return
        for rel, content in want.items():
            p = self.root / rel
            if not p.exists() or p.read_text(encoding="utf-8") != content:
                self.err("GEN-STALE", rel, "generated file differs from its inputs; run scripts/generate.py")


def lint(root, today=None, release=False, disabled=(), denylist=(), reviewer_accounts=None,
         pr_author=None, changed_files=None, cache_dir=None, feed_cap=24576):
    root = Path(root)
    if reviewer_accounts is None:
        cfg = root / "scripts" / "lint_config.json"
        reviewer_accounts = json.loads(cfg.read_text())["reviewer_accounts"] if cfg.exists() else []
    today = dt.date.fromisoformat(today) if isinstance(today, str) else (today or dt.date.today())
    return Linter(root, today, release, disabled, denylist, reviewer_accounts,
                  pr_author, changed_files, cache_dir, feed_cap).run()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--release", action="store_true", help="unfilled placeholders become errors")
    ap.add_argument("--today")
    ap.add_argument("--pr-author")
    ap.add_argument("--changed-file", action="append", default=None)
    ap.add_argument("--cache")
    a = ap.parse_args(argv)
    import os
    dl = []
    if os.environ.get("AICR_DENYLIST"):
        dl = Path(os.environ["AICR_DENYLIST"]).read_text(encoding="utf-8").splitlines()
    issues = lint(a.root, a.today, a.release, denylist=dl, pr_author=a.pr_author,
                  changed_files=a.changed_file, cache_dir=a.cache)
    for sev, code, path, msg in issues:
        print(f"{sev.upper()} {code} {path}: {msg}")
    errs = sum(1 for i in issues if i[0] == "error")
    print(f"{errs} error(s), {len(issues) - errs} warning(s)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
