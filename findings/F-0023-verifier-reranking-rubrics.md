<details><summary>Metadata</summary>

```yaml
id: F-0023
title: "Scoring parallel candidate patches with an agent-written rubric beat other verifiers in one study"
takeaway: "Generating several candidate patches and picking one by an agent-written, repository-specific rubric scored at least 3.5 points above the strongest baseline verifier on SWE-Bench Verified, without running tests."
topic: frameworks
status: current
verdict: watch
evidence_level: E3
direction: positive
practical_value: 2
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0053]
independent_sources: 1
vendor_only: false
replicated: false
controlled: false
public_harness: true
disclosed_methodology: true
tool_vendors: []
supersedes: []
superseded_by: []
retired_reason:
vocabulary_version: 2
decision_points: [harness-config]
applies_when: "A team already samples several candidate patches per task and needs a way to choose one where tests are slow or missing."
not_when: "A fast, trusted test suite can select the candidate."
prerequisites: [multiple candidate patches per task]
effort: large
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# Scoring parallel candidate patches with an agent-written rubric beat other verifiers in one study

**Verdict: watch.** Generating several candidate patches and picking one by an agent-written, repository-specific rubric scored at least 3.5 points above the strongest baseline verifier on SWE-Bench Verified, without running tests. [S-0053]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| 54.2% on Qwen3-Coder-30B-A3B [S-0053] | Strongest baseline verifier, at least 3.5 points lower [S-0053] | SWE-Bench Verified [S-0053] | E3 |

<details><summary>Claims and proof</summary>

- On SWE-Bench Verified under parallel test-time scaling, Agentic Rubrics scored 54.2% on Qwen3-Coder-30B-A3B and 40.6% on Qwen3-32B, at least 3.5 percentage points above the strongest baseline in the authors' comparison set [S-0053]. Quote (Abstract): "On SWE-Bench Verified under parallel TTS evaluation, Agentic Rubrics achieve a score of 54.2% on Qwen3-Coder-30B-A3B and 40.6% on Qwen3-32B, with at least a +3.5 percentage-point gain over the strongest baseline in our comparison set."

</details>

<details><summary>Method, limits and confounders</summary>

One study, read from the abstract page; the baseline scores are not on it. The authors propose the method they evaluate. Open models only.

</details>

<details><summary>Small A/B test</summary>

Not a small test: only relevant if you already generate several candidates per task. Then compare rubric selection with your current selector on thirty tasks.

</details>

<details><summary>Sources</summary>

- S-0053: [Agentic Rubrics as Contextual Verifiers for SWE Agents](https://arxiv.org/abs/2601.04171) (Authors listed on the arXiv page (not a tool vendor); preprint; v1, published 2026-01-07, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261120062750/https://arxiv.org/abs/2601.04171); sha256:f7f688bbf80a3dbcf1e7424e418f3df3384eb987a07addbc440c535df9f02087)

</details>
