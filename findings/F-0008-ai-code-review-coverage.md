<details><summary>Metadata</summary>

```yaml
id: F-0008
title: "AI code review catches a minority of known defects; keep human review"
takeaway: "Two benchmarks found AI review tools detect a minority of known or human-flagged defects, and a field study found their effect on code changes varies widely."
topic: review
status: current
verdict: test
evidence_level: E3
direction: negative
practical_value: 4
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0014, S-0015, S-0016]
independent_sources: 3
vendor_only: false
replicated: false
controlled: false
public_harness: true
disclosed_methodology: true
tool_vendors: []
supersedes: []
superseded_by: []
retired_reason:
vocabulary_version: 1
decision_points: [review-process]
applies_when: "A team is considering AI code review as a replacement for, or addition to, human review."
not_when: "AI review is already run alongside human review with its hit rate measured."
prerequisites: [a record of issues found in human review]
effort: small
amendments:
  - "2026-12-23: Added the maintainers' own descriptive measurement of reviewer disagreement on an AI review panel, X-0001; it adds context and does not change the verdict."
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# AI code review catches a minority of known defects; keep human review

**Verdict: test.** Two benchmarks found AI review tools detect a minority of known or human-flagged defects, and a field study found their effect on code changes varies widely. [S-0014, S-0015, S-0016]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| 15-31% of human-flagged issues detected [S-0014] | Human reviewer comments | 8 frontier models, diff-only setting [S-0014] | E3 |

The maintainers also took a descriptive measurement of how often the reviewers on an AI review panel in a private repository disagreed ([X-0001](../experiments/X-0001-ai-review-panel-disagreement.md)); it does not show that a panel beats a single reviewer.

<details><summary>Claims and proof</summary>

- On the diff-only configuration, 8 frontier models detected 15-31% of human-flagged issues [S-0014]. Quote (Abstract): "8 frontier models detect only 15-31% of human-flagged issues on the diff-only configuration"
- The strongest review systems detected about one-third of known defects, and Gemini Code Assist detected 8.1% [S-0015]. Quote (Abstract): "Even the strongest systems detect only about one-third of known defects (KDDR $\approx$ 33\%), and Gemini Code Assist detects 8.1\%."
- The study analysed more than 22,000 review comments from 16 AI code review actions in 178 repositories [S-0016]. Quote (Abstract): "We present a large-scale empirical study of 16 popular AI-based code review actions for GitHub workflows, analyzing more than 22,000 review comments in 178 repositories."
- The authors report that adoption is growing while effectiveness varies widely [S-0016]. Quote (Abstract): "Our findings show that, while adoption is growing, effectiveness varies widely."

</details>

<details><summary>Method, limits and confounders</summary>

Both benchmarks score against defects that humans found, and use model judges. They do not show whether AI review adds value on top of human review. The field study reports wide variation without one overall rate in its abstract.

</details>

<details><summary>Small A/B test</summary>

Run an AI reviewer on every pull request for a month without acting on its comments automatically. Count how many issues raised by human reviewers it also raised, and how many valid issues it found that humans missed.

</details>

<details><summary>Sources</summary>

- S-0014: [SWE-PRBench: Benchmarking AI Code Review Quality Against Pull Request Feedback](https://arxiv.org/abs/2603.26130) (v1, first submitted 2026-03-27, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261101152554/https://arxiv.org/abs/2603.26130); sha256:875c16e06b9f8da5d23a3fec28578ad6b1f992845f697f18df98abb6dd0a4251)
- S-0015: [CR-Bench-v2: Evaluating the Real-World Utility of AI Code Review Agents](https://arxiv.org/abs/2611.02566) (v2, first submitted 2026-11-02, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261105143520/https://arxiv.org/abs/2611.02566); sha256:5b6cb37b7cf8d34f5986a1764dd8cfe9ac61978c6a3b2d4c540d51138655f027)
- S-0016: [Does AI Code Review Lead to Code Changes? A Case Study of GitHub Actions](https://arxiv.org/abs/2508.18771) (v2, first submitted 2025-08-26, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261125050413/https://arxiv.org/abs/2508.18771); sha256:b7fb49a1633c49d92846a80ff560de9da0be6aa26b8fc4653de5fac2e243f734)

</details>
