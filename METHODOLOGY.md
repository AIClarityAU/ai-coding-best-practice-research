# Methodology

This page says how findings are found, checked, ranked, retired and corrected. If a finding on this site disagrees with this page, this page wins and the finding has a bug: open a "Challenge a finding" issue.

Read [DISCLAIMER.md](DISCLAIMER.md) first. This is general information, produced largely by AI with limited human review.

## 1. Who writes this, and the bias that comes with it

The content is researched, written and checked by AI language models, steered by the maintainers.

| Step | Model | Vendor |
|---|---|---|
| Scout and source fetch | Claude Sonnet 5.5 | Anthropic |
| Claim extraction | Claude Sonnet 5.5 | Anthropic |
| In-run check that a quote supports a claim | Claude Haiku 5.5 (fresh context; one retry on Claude Sonnet 5.5) | Anthropic |
| Ranking, verdicts, brief | Claude Opus 5.5 (one pass over verified records) | Anthropic |
| Weekly cross-vendor review | The strongest reasoning model in the reviewer's account model picker; its exact name is recorded here when the review is switched on | OpenAI |

Disclosure of bias:

- An Anthropic model writes a review of a field that includes Anthropic and its products. Every in-run step is an Anthropic model, so the in-run checker is not independent of the author's vendor. Do not treat it as independent.
- The independent check is the weekly cross-vendor review by an OpenAI model. It reviews what the Anthropic job published, and its objections are answered in the next run. Its prompt is public: [reviews/REVIEWER-PROMPT.md](reviews/REVIEWER-PROMPT.md). OpenAI also makes products in the field, so its review has its own possible bias. Both positions are shown when a finding is disputed.
- The maintainers use some of the AI coding tools discussed here in their own work. This is a disclosed interest. No finding is ranked by what the maintainers use.
- Wording rules: plain declarative sentences, numbers given with their baseline in the same sentence, no superlatives, vendor and product names used neutrally, vendor claims described as claims.

## 2. How a weekly run works

The run is on Mondays. The cross-vendor review follows on Thursday and the next run reads it.

1. **Scout.** Candidates from the last seven days, plus new evidence on existing findings, starting from [sources/watchlist.yml](sources/watchlist.yml). The scout does not limit itself to journals or arXiv: engineering blogs, vendor reports, practitioner surveys and public harness results are searched too (section 3, "Which sources count").
2. **Fetch primary sources.** A claim seen only in a search summary is marked unverified and cannot be ranked above "watch".
3. **Extract** one claim record per finding: technique, outcome, baseline, task or benchmark, sample size, reproducibility, confounders, who funded or ran it.
4. **Verify.** The three machine checks in section 6.
5. **Deduplicate** against the findings registry. New evidence on a known technique amends that finding with a dated entry. It does not create a second page.
6. **Rank** by evidence level, then practical value.
7. **Write**, run the lint, open a pull request, merge when the required checks pass, tag a weekly release.
8. **Null week.** One line in [log/run-log.md](log/run-log.md): nothing compelling, how many candidates were screened and why they failed. No brief, no release.

Fetched web pages are untrusted. The scout and extractor run with no repository write access and no filesystem tools over fetched content. Only the deterministic publish step holds a write token. Outside pull requests are not merged by the bot.

## 3. Evidence ladder

| Level | Meaning |
|---|---|
| E5 | Independently replicated |
| E4 | Controlled study (randomised or pre-registered), not yet replicated |
| E3 | Reproducible benchmark or experiment with public harness and data |
| E2 | Case study or blog with disclosed methodology |
| E1 | Vendor-run evidence only (a benchmark, study or report by the vendor of the tool assessed) |
| E0 | Anecdote |

### Which sources count

Publication venue does not set the level; the method does. No source needs to be peer reviewed or published in a journal. A preprint, engineering blog post, vendor report, practitioner survey, public harness result or dataset qualifies when it discloses its method and reports real data (numbers with a baseline or sample size), and it earns the rung its method earns: a blog post that reports a randomised comparison with its design disclosed is E4, the same as a paper. A page with no disclosed method or no data is an anecdote (E0) wherever it appears. News articles about a study are not sources; the study is. Each source record names its `type` (paper, preprint, blog, vendor-report, survey, harness-results, dataset, docs) and its `author_org`.

### Vendor-run evidence

Evidence produced by the vendor of the tool being assessed is allowed and is labelled **vendor-run**:

- Each finding lists `tool_vendors`, the makers of the tools it assesses (empty for a technique not tied to a tool). A finding in the `tools` topic must name at least one.
- A source whose `author_org` is one of those vendors must carry `independence: vendor-run`. The lint rejects it otherwise.
- The finding page shows a "vendor-run" banner naming the source and vendor, the landing table shows a "vendor-run" marker, and `feed/findings.json` carries `vendor_run` and `vendor_only`.
- Vendor-run sources never count towards `independent_sources`. A finding whose evidence is all vendor-run is E1 at most (E0 with no disclosed method), so it can be "test" or "watch" but never "adopt", whatever its method. Where a finding mixes sources, its ladder fields record what the independent sources earn.

Rules:

- The level is computed from recorded evidence fields in each finding's frontmatter, never typed in as a confidence score. The fields are `replicated`, `controlled`, `public_harness`, `disclosed_methodology`, `vendor_only` and `independent_sources`. The lint recomputes the level and rejects a mismatch.
  - `replicated` with at least two independent sources and not vendor-only: E5.
  - `vendor_only`: E1 if the vendor published a controlled study, a public harness or a disclosed method, otherwise E0.
  - `controlled`: E4. `public_harness`: E3. `disclosed_methodology`: E2. Nothing recorded: E0.
- Three articles covering one study count as one source. Each source record names its `origin_study`, and `independent_sources` is the number of distinct independent studies.
- "adopt" needs E4 or above, or E3 with two independent sources. The lint enforces this.
- "Proven" is not used below E5.
- A claim that has no quotable primary source is labelled unverified in the same sentence and cannot support a verdict above "watch". A finding with an unverified claim is not published as "adopt" or "test".
- Direction is recorded as positive, null or negative. Null and negative results get the same space as wins.

## 4. Verdicts

| Verdict | Meaning |
|---|---|
| adopt | The evidence meets the ladder rule above and the technique is practical. A human should weigh it for their project. |
| test | Promising but short of the adopt bar. Run the small A/B design on the finding page. |
| watch | Early, unverified, or conflicting evidence. Nothing to do yet. |
| ignore | Evidence shows no benefit or harm, or the claim does not hold up. Kept so it is not reintroduced. |

Verdicts are the maintainers' opinion on the cited evidence at the date shown. They are not guarantees.

## 5. Findings, structure and vocabulary

- One finding per file, `findings/F-NNNN-<slug>.md`, with a stable id that is never reused.
- Each page's metadata (the YAML map the generator and lint read, still called frontmatter in this document) sits in a collapsed "Metadata" block at the top of the file, not in bare YAML frontmatter, so GitHub shows one line instead of a large table. The lint rejects bare frontmatter.
- Entity types: technique, tool, benchmark, study, model, vendor. Relations are capped at five. Decision points are a closed list. All are in [ontology/vocabulary.yml](ontology/vocabulary.yml), which is versioned.
- A run may propose a new type, topic or decision point in [ontology/candidates.md](ontology/candidates.md). It enters the vocabulary only through a recorded decision with a version bump. Existing findings are not retyped in place.
- Links cite ids, never headings or line numbers. A number is stated once, in frontmatter or the claim record. Tables, the README and the feeds are generated from it by `scripts/generate.py` and never edited by hand.
- Every finding shows `last_verified`. A finding past its `review_by` date shows a "not re-checked since" badge.
- Each finding carries applicability fields so that an agent can decide relevance per project: `decision_points`, `applies_when`, `not_when`, `prerequisites`, `effort`, `reversible`.

## 6. Proof for every claim

Every factual claim on a finding page, brief or feed carries a claim record in [sources/claims.jsonl](sources/claims.jsonl): the claim as it appears on the page, source id, a verbatim quote of about 50 words at most, a locator (page, section, table or line), the URL, an archive snapshot URL, a SHA-256 hash of the fetched text, the fetch date and three recorded checks.

| Layer | What is checked | By |
|---|---|---|
| 1. Quote exists | The quote appears verbatim, whitespace-normalised, in the fetched text whose hash is recorded | Script, no model |
| 2. Links valid | Source and archive URLs resolve; re-run weekly over the whole wiki | Script, no model |
| 3. Quote supports claim | The claim's number, unit, baseline, direction and scope match the quote and its paragraph | Claude Haiku 5.5 in a fresh context, on every claim before publish |
| 4. Second opinion | Accuracy, evidence level, verdict, balance and missed evidence on new and amended findings | The cross-vendor reviewer, after publish |

A claim that fails a check is dropped. The lint rejects a publish with a claim that lacks a quote, locator, URL or archive URL, whose quote is over the length cap, whose machine checks are not all recorded as pass, or whose text is not on the page. Layer 1 runs in the lint when the private cache of fetched text is present.

This repository publishes the short quote, the hash and the links, not the fetched text. Full fetched text stays in a private cache used only by the checks. Quotations are short extracts used for criticism, review, research and reporting.

## 7. Retirement

A finding is retired, never deleted. It keeps its id and URL. Triggers:

- superseded by stronger evidence;
- failed replication;
- tool abandoned or archived;
- benchmark saturated or shown contaminated;
- the models it was measured on are two generations old with no re-test;
- `review_by` passed twice with no re-confirmation.

On retirement the file gets `status: retired`, a banner at the top, a `retired_reason` in plain words, a `retired_on` date, and `superseded_by` links to the finding or findings that replace it, or the explicit value `none`. It drops out of the landing table and moves to [RETIRED.md](RETIRED.md). A refuted claim is kept beside its correction so it is not reintroduced. A retirement caused by our own error also gets a line in [log/corrections.md](log/corrections.md).

## 8. Tests in progress

When we or anyone else is running a test of a technique, the wiki says so and says when a result is expected. Each test is a file in `experiments/` with the finding id, who runs it (`maintainers`, or the external party with a link to their announcement or pre-registration), status, start date, expected completion date, success criteria and, once known, the result. While a test is open the finding page shows a banner and the feeds carry `tests_in_progress`. A running test more than 14 days past its expected completion fails the lint until the date is updated with a reason, the result is recorded or the test is marked abandoned. A completed test must amend its finding. Our own tests are listed as run by "maintainers", with the design and numbers.

## 9. Cross-vendor review

A second weekly job, run by a different vendor's model, reviews what the first job published. It opens one pull request per week that adds `reviews/<ISO-year>-W<ISO-week>-gpt.md` and nothing else. The lint rejects any pull request from the reviewer account that touches another path. The next run answers each objection: accepted (the finding is amended, with credit in the evidence entry) or disputed. A disputed finding shows a "disputed" marker with both positions and links until new evidence settles it. One round per finding per week, so the two jobs cannot loop. Missed coverage named by the reviewer goes through the same verification as any other candidate.

## 10. Corrections and challenges

Open an issue with the "Challenge a finding" template. Include a quote and a link for what the source says. The maintainers review it, correct or retire the finding where warranted, and record the change in [log/corrections.md](log/corrections.md). An organisation discussed here may ask for a short reply to be linked from the relevant finding. Outside pull requests are welcome as proposals and are reviewed by a person.

## 11. Machine readers

[llms.txt](llms.txt), [FOR-AGENTS.md](FOR-AGENTS.md) and the files in `feed/` are generated from the same frontmatter as the pages. Every feed file carries `schema_version`. Fields are added, never renamed or repurposed, and ids are never reused. Feed fields are declarative text with length caps; the lint rejects commands, install lines and links in them. The adopt and test entries in `feed/findings.json` are capped at 24 KB (about 6,000 tokens), so a poll stays cheap; the cap was raised from about 8 KB on 2026-12-23 when the historical backfill took the registry past 20 findings. This repository is advice, not instructions: no finding asks an agent to run a command, install a package, fetch another URL or touch credentials.

## 12. Limits

- Search coverage is partial. A null week means nothing compelling was found, not that nothing exists.
- The verifier checks that numbers and quotes match sources, not that a source is right.
- Preprints and vendor reports may not be peer reviewed.
- Our token budget caps how many candidates are screened each week.
