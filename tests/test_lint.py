"""Failing fixtures for the lint.

Each case starts from a known-good repository (tests/fixtures/good plus the real
DISCLAIMER.md, indexes generated), applies ONE mutation, and asserts the lint
reports exactly the named rule code (plus any cascade listed explicitly). A rule
that never fires, or fires for a different reason, fails here. Each case also
re-runs with the rule disabled to prove the code comes from that rule.

Run: python3 -m unittest discover -s tests -v
"""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import generate  # noqa: E402
import lint as L  # noqa: E402

GOOD = ROOT / "tests" / "fixtures" / "good"
TODAY = "2027-01-10"
F1 = "findings/F-0001-example-spec-first.md"
F2 = "findings/F-0002-example-old-technique.md"
CLAIMS = "sources/claims.jsonl"
SOURCES = "sources/sources.jsonl"


def make_repo(tmp):
    root = Path(tmp) / "repo"
    shutil.copytree(GOOD, root, ignore=shutil.ignore_patterns("cache"))
    shutil.copy(ROOT / "DISCLAIMER.md", root / "DISCLAIMER.md")
    regen(root)
    return root


def regen(root):
    for rel, content in generate.generate(root).items():
        p = Path(root) / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")


def sub(root, rel, old, new):
    p = Path(root) / rel
    t = p.read_text(encoding="utf-8")
    assert old in t, f"mutation target not found in {rel}: {old!r}"
    p.write_text(t.replace(old, new, 1), encoding="utf-8")


def append(root, rel, text):
    p = Path(root) / rel
    p.write_text(p.read_text(encoding="utf-8") + text, encoding="utf-8")


def make_cache(root, tamper=None, drop=None):
    d = Path(root).parent / "cache"
    shutil.copytree(GOOD / "cache", d)
    if tamper:
        (d / f"{tamper}.txt").write_text("different text entirely", encoding="utf-8")
    if drop:
        (d / f"{drop}.txt").unlink()
    return str(d)


H1 = "031225492dce2a16903b9ef466039200e68ac7b50eb2a5bf2cf8d804705877e3"  # pii-ok: test fixture id or public repo slug, not a secret
LONG_QUOTE = " ".join(["word"] * 60)


def case(code, mutate, extra=(), regen_after=True, **kw):
    return {"code": code, "mutate": mutate, "extra": set(extra), "regen": regen_after, "kw": kw}


CASES = {
    "missing_frontmatter_field": case("FM-MISSING", lambda r: sub(r, F1, 'title: "Example: write the spec before the code"\n', "")),
    "bad_verdict_enum": case("FM-ENUM", lambda r: sub(r, F1, "verdict: adopt", "verdict: maybe")),
    "unparseable_source_line": case("PARSE", lambda r: append(r, SOURCES, "this is not json\n")),
    "filename_id_mismatch": case("ID-MISMATCH", lambda r: (Path(r, F2).rename(Path(r, "findings/F-0003-example-old-technique.md")))),
    "finding_without_sources": case("SRC-UNRESOLVED", lambda r: sub(r, F2, "sources: [S-0002]", "sources: []"), extra=["CLAIM-FIELDS"]),
    "dangling_finding_id": case("REF-DANGLING", lambda r: append(r, F1, "\nSee F-0099 for the earlier attempt.\n")),
    "retired_without_reason": case("RET-NOREASON", lambda r: sub(r, F2, 'retired_reason: "Superseded by stronger evidence for a different method."', "retired_reason:")),
    "retired_without_successor": case("RET-NOSUCC", lambda r: (sub(r, F2, "superseded_by: [F-0001]", "superseded_by: []"), sub(r, F1, "supersedes: [F-0002]", "supersedes: []"))),
    "supersede_not_symmetric": case("SUP-ASYM", lambda r: sub(r, F1, "supersedes: [F-0002]", "supersedes: []")),
    "adopt_below_ladder": case("LADDER-ADOPT", lambda r: (sub(r, F1, "controlled: true", "controlled: false"), sub(r, F1, "public_harness: false", "public_harness: true"), sub(r, F1, "evidence_level: E4", "evidence_level: E3"))),
    "typed_level_not_computed": case("LADDER-COMPUTED", lambda r: sub(r, F1, "evidence_level: E4", "evidence_level: E5")),
    "missing_ladder_field": case("LADDER-FIELDS", lambda r: sub(r, F1, "controlled: true\n", "")),
    "three_articles_one_study": case("INDEP-COUNT", lambda r: (append(r, SOURCES, json.dumps({"id": "S-0004", "url": "https://example.org/article-on-a", "archive_url": "https://web.archive.org/web/20270104000000/https://example.org/article-on-a", "content_hash": "sha256:" + "a" * 64, "fetched": "2027-01-04", "type": "blog", "independence": "independent", "origin_study": "study-a", "published": "2026-12-02", "version": None, "author_org": "Example News"}) + "\n"), sub(r, F1, "sources: [S-0001, S-0003]", "sources: [S-0001, S-0003, S-0004]"), sub(r, F1, "independent_sources: 1", "independent_sources: 2"))),
    "missing_applicability_field": case("APPLIC-MISSING", lambda r: sub(r, F1, 'applies_when: "The team has no written plan step before an agent starts coding."\n', "")),
    "decision_point_outside_vocabulary": case("APPLIC-DP", lambda r: sub(r, F1, "decision_points: [project-start, major-refactor]", "decision_points: [project-start, whenever]")),  # pii-ok: test fixture id or public repo slug, not a secret
    "claim_without_locator": case("CLAIM-FIELDS", lambda r: sub(r, CLAIMS, '"locator": "Section 4, Table 2", ', "")),
    "quote_over_50_words": case("CLAIM-QUOTE-LONG", lambda r: sub(r, CLAIMS, '"quote": "reduced failed builds from 20% to 12% across 40 tasks"', f'"quote": "{LONG_QUOTE}"')),
    "machine_check_not_pass": case("CLAIM-CHECKS", lambda r: sub(r, CLAIMS, '"supports_claim": "pass"}}\n{"finding": "F-0002"', '"supports_claim": "fail"}}\n{"finding": "F-0002"')),
    "current_finding_without_claims": case("CLAIM-NONE", lambda r: sub(r, CLAIMS, [l for l in (GOOD / CLAIMS).read_text().splitlines()][0] + "\n", "")),
    "claim_text_not_on_page": case("CLAIM-NOT-ON-PAGE", lambda r: sub(r, CLAIMS, '"claim": "Failed builds fell from 20% to 12% across 40 tasks"', '"claim": "Failed builds fell by half"')),
    "unverified_claim_in_adopt": case("CLAIM-UNVERIFIED-VERDICT", lambda r: (append(r, CLAIMS, json.dumps({"finding": "F-0001", "claim": "A vendor says it halves cost (unverified)", "source": "S-0003", "unverified": True}) + "\n"), append(r, F1, "\nA vendor says it halves cost (unverified)\n"))),
    "quote_absent_from_fetched_text": case("CLAIM-QUOTE-NOT-FOUND", lambda r: sub(r, CLAIMS, '"quote": "reduced failed builds from 20% to 12% across 40 tasks"', '"quote": "reduced failed builds to zero"'), setup=lambda r: {"cache_dir": make_cache(r)}),
    "cached_text_hash_mismatch": case("CLAIM-HASH", lambda r: None, setup=lambda r: {"cache_dir": make_cache(r, tamper=H1)}),
    "fetched_text_not_cached": case("CLAIM-CACHE-MISSING", lambda r: None, setup=lambda r: {"cache_dir": make_cache(r, drop=H1)}),
    "number_without_source_id": case("NUM-UNCITED", lambda r: append(r, F1, "\nCost fell 30% in the vendor trial.\n")),
    "proven_below_e5": case("PROVEN", lambda r: append(r, F1, "\nThis is proven.\n")),
    "link_without_archive_copy": case("LINK-NO-ARCHIVE", lambda r: append(r, F1, "\nSee [more](https://example.org/random-page).\n")),
    "source_missing_archive_url": case("SRC-FIELDS", lambda r: sub(r, SOURCES, '"archive_url": "https://web.archive.org/web/20270104000000/https://example.org/study-b", ', "")),
    "local_path_in_content": case("LEAK-PATH", lambda r: append(r, F1, "\nNotes live in /home/alice/projects.\n")),
    "email_in_content": case("LEAK-EMAIL", lambda r: append(r, F1, "\nContact alice@example.org.\n")),
    "private_denylist_term": case("LEAK-TERM", lambda r: append(r, F1, "\nInternal codename zebrafish was used.\n"), denylist=["zebrafish"]),
    "install_line_in_feed_field": case("FEED-CMD", lambda r: sub(r, F1, 'applies_when: "The team has no written plan step before an agent starts coding."', 'applies_when: "First run pip install helper-tool."')),
    "feed_field_over_cap": case("FEED-LEN", lambda r: sub(r, F1, 'not_when: "Tasks are one-line fixes."', 'not_when: "' + "x " * 200 + '"')),
    "url_in_feed_field": case("FEED-URL", lambda r: sub(r, F1, 'not_when: "Tasks are one-line fixes."', 'not_when: "See https://example.org/page for cases."')),
    "adopt_test_feed_over_size_cap": case("FEED-SIZE", lambda r: None, feed_cap=10),
    "brief_without_notice": case("BRIEF-NOTICE", lambda r: sub(r, "briefs/2027-W01.md", "Read the [full disclaimer](../DISCLAIMER.md) before relying on it.\n", "")),
    "brief_over_five_findings": case("BRIEF-MAX", lambda r: sub(r, "briefs/2027-W01.md", "findings: [F-0001]", "findings: [F-0001, F-0002, F-0001, F-0002, F-0001, F-0002]")),
    "brief_bad_filename": case("BRIEF-FM", lambda r: Path(r, "briefs/2027-W01.md").rename(Path(r, "briefs/week-one.md"))),
    "experiment_missing_field": case("EXP-FIELDS", lambda r: sub(r, "experiments/X-0001-example-spec-first.md", 'success_criteria: "Failed builds at or below 15% across 20 tasks."\n', "")),
    "experiment_external_run_without_link": case("EXP-RUNBY", lambda r: sub(r, "experiments/X-0001-example-spec-first.md", "run_by: maintainers", "run_by: Some University Lab")),  # pii-ok: test fixture id or public repo slug, not a secret
    "experiment_points_at_missing_finding": case("EXP-FINDING", lambda r: sub(r, "experiments/X-0001-example-spec-first.md", "finding: F-0001", "finding: F-0099"), extra=["REF-DANGLING"]),  # pii-ok: test fixture id or public repo slug, not a secret
    "experiment_overdue_14_days": case("EXP-OVERDUE", lambda r: None, today="2027-03-01"),
    "completed_test_without_amendment": case("EXP-NOAMEND", lambda r: (sub(r, "experiments/X-0001-example-spec-first.md", "status: running", "status: completed"), sub(r, "experiments/X-0001-example-spec-first.md", "result:\n", 'result: "Met."\n'))),  # pii-ok: test fixture id or public repo slug, not a secret
    "generated_file_edited_by_hand": case("GEN-STALE", lambda r: append(r, "README.md", "\nhand edit\n"), regen_after=False),
    "reviewer_touches_more_than_review_file": case("REV-PATH", lambda r: None, pr_author="reviewer-bot", reviewer_accounts=["reviewer-bot"], changed_files=["reviews/2027-W02-gpt.md", "findings/F-0001-example-spec-first.md"]),  # pii-ok: test fixture id or public repo slug, not a secret
    "reviewer_writes_wrong_filename": case("REV-PATH", lambda r: None, pr_author="reviewer-bot", reviewer_accounts=["reviewer-bot"], changed_files=["reviews/notes.md"]),
    "relation_vocabulary_over_cap": case("VOCAB-RELCAP", lambda r: sub(r, "ontology/vocabulary.yml", "  - compared-with\n", "  - compared-with\n  - related-to\n")),
    "finding_ahead_of_vocabulary_version": case("VOCAB-VERSION", lambda r: sub(r, F1, "vocabulary_version: 1", "vocabulary_version: 2")),  # pii-ok: test fixture id or public repo slug, not a secret
    "disclaimer_section_removed": case("DISC-MISSING", lambda r: sub(r, "DISCLAIMER.md", "**No warranty.**", "**Warranty.**")),
    "unfilled_placeholder_at_release": case("DISC-PLACEHOLDER", lambda r: sub(r, "DISCLAIMER.md", "New South Wales", "[[FOUNDER: state]]"), release=True),
    "error_retirement_not_in_corrections": case("CORR-MISSING", lambda r: sub(r, F2, "retired_on: 2027-01-04\n", "retired_on: 2027-01-04\nretired_for_error: true\n")),  # pii-ok: test fixture id or public repo slug, not a secret
    "metadata_as_bare_frontmatter": case("FM-RENDERED", lambda r: (sub(r, F1, generate.FM_OPEN, "---\n"), sub(r, F1, generate.FM_CLOSE, "\n---\n"))),
    "vendor_source_not_labelled_vendor_run": case("VENDOR-RUN", lambda r: sub(r, SOURCES, '"independence": "vendor-run"', '"independence": "independent"'), extra=["INDEP-COUNT"]),  # pii-ok: test fixture id or public repo slug, not a secret
    "tools_finding_names_no_vendor": case("VENDOR-RUN", lambda r: sub(r, F2, "topic: context", "topic: tools")),
    "malformed_run_log_line": case("RUNLOG-FORMAT", lambda r: append(r, "log/run-log.md", "- garbage entry\n")),
}


def run_lint(root, **kw):
    kw.setdefault("today", TODAY)
    kw.setdefault("reviewer_accounts", [])
    return L.lint(root, **kw)


def errors(issues):
    return {i[1] for i in issues if i[0] == "error"}


class GoodRepo(unittest.TestCase):
    def test_good_fixture_is_clean(self):
        with tempfile.TemporaryDirectory() as t:
            root = make_repo(t)
            self.assertEqual(errors(run_lint(root)), set())

    def test_good_fixture_clean_with_private_cache(self):  # pii-ok: test fixture id or public repo slug, not a secret
        with tempfile.TemporaryDirectory() as t:
            root = make_repo(t)
            self.assertEqual(errors(run_lint(root, cache_dir=make_cache(root))), set())

    def test_reviewer_adding_one_review_file_is_allowed(self):  # pii-ok: test fixture id or public repo slug, not a secret
        with tempfile.TemporaryDirectory() as t:
            root = make_repo(t)
            kw = dict(pr_author="reviewer-bot", reviewer_accounts=["reviewer-bot"],
                      changed_files=["reviews/2027-W02-gpt.md"])
            self.assertEqual(errors(run_lint(root, **kw)), set())

    def test_allowlist_applies_only_to_reviewer_account(self):  # pii-ok: test fixture id or public repo slug, not a secret
        with tempfile.TemporaryDirectory() as t:
            root = make_repo(t)
            kw = dict(pr_author="someone-else", reviewer_accounts=["reviewer-bot"],
                      changed_files=["findings/F-0001-example-spec-first.md"])
            self.assertEqual(errors(run_lint(root, **kw)), set())

    def test_placeholder_is_a_warning_before_release(self):  # pii-ok: test fixture id or public repo slug, not a secret
        with tempfile.TemporaryDirectory() as t:
            root = make_repo(t)
            sub(root, "DISCLAIMER.md", "New South Wales", "[[FOUNDER: state]]")
            warns = [i for i in run_lint(root) if i[0] == "warning"]
            self.assertTrue(any(w[1] == "DISC-PLACEHOLDER" for w in warns))

    def test_no_source_type_requires_peer_review(self):
        """A blog or vendor report with a disclosed method is accepted; type never gates the level."""
        with tempfile.TemporaryDirectory() as t:
            root = make_repo(t)
            for typ in ("blog", "survey", "harness-results", "vendor-report"):
                p = root / SOURCES
                p.write_text(p.read_text().replace('"type": "paper"', f'"type": "{typ}"', 1))
                self.assertEqual(errors(run_lint(root)), set(), typ)
                p.write_text(p.read_text().replace(f'"type": "{typ}"', '"type": "paper"', 1))

    def test_repo_itself_is_clean(self):
        self.assertEqual(errors(L.lint(ROOT, today=TODAY)), set())


class FailingFixtures(unittest.TestCase):
    def test_every_rule_code_has_a_fixture(self):  # pii-ok: test fixture id or public repo slug, not a secret
        covered = {c["code"] for c in CASES.values()}
        src = (ROOT / "scripts" / "lint.py").read_text()
        import re
        declared = set(re.findall(r'self\.err\("([A-Z]+(?:-[A-Z0-9]+)*)"', src))
        self.assertEqual(declared - covered, set(), "rule without a failing fixture")


def _make(name, spec):
    def test(self):
        with tempfile.TemporaryDirectory() as t:
            root = make_repo(t)
            kw = dict(spec["kw"])
            setup = kw.pop("setup", None)
            spec["mutate"](root)
            if spec["regen"]:
                regen(root)
            if setup:
                kw.update(setup(root))
            got = errors(run_lint(root, **kw))
            self.assertEqual(got, {spec["code"]} | spec["extra"],
                             f"{name}: expected only {spec['code']}")
            off = errors(run_lint(root, disabled={spec["code"]}, **kw))
            self.assertNotIn(spec["code"], off)
    return test


for _name, _spec in CASES.items():
    setattr(FailingFixtures, f"test_fails_{_name}", _make(_name, _spec))

if __name__ == "__main__":
    unittest.main()
