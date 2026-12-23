<details><summary>Metadata</summary>

```yaml
id: F-0001
title: "Measure AI coding speed-ups on your own team instead of assuming them"
takeaway: "In one randomised trial, experienced developers on mature repositories they knew well were slower with early-2025 AI tools, while believing they were faster."
topic: evals
status: current
verdict: test
evidence_level: E4
direction: negative
practical_value: 4
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0001]
independent_sources: 1
vendor_only: false
replicated: false
controlled: true
public_harness: false
disclosed_methodology: true
tool_vendors: []
supersedes: []
superseded_by: []
retired_reason:
vocabulary_version: 1
decision_points: [project-start, review-process]
applies_when: "Experienced developers use AI coding tools on mature codebases they already know well, and the team assumes a speed-up."
not_when: "The team has already timed comparable tasks with and without AI on its own work."
prerequisites: [a way to time comparable tasks with and without AI]
effort: medium
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# Measure AI coding speed-ups on your own team instead of assuming them

**Verdict: test.** In one randomised trial, experienced developers on mature repositories they knew well were slower with early-2025 AI tools, while believing they were faster. [S-0001]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| Completion time 19% longer with AI allowed [S-0001] | AI disallowed, same developers | 16 developers, 246 tasks [S-0001] | E4 |

<details><summary>Claims and proof</summary>

- Allowing early-2025 AI tools increased task completion time by 19% compared with tasks where AI was disallowed [S-0001]. Quote (Abstract): "we find that allowing AI actually increases completion time by 19%--AI tooling slowed developers down."
- 16 developers with moderate AI experience completed 246 tasks in mature projects where they had an average of 5 years of prior experience [S-0001]. Quote (Abstract): "16 developers with moderate AI experience complete 246 tasks in mature projects on which they have an average of 5 years of prior experience."
- After the study, developers estimated that AI had reduced their completion time by 20% [S-0001]. Quote (Abstract): "After completing the study, developers estimate that allowing AI reduced completion time by 20%."

</details>

<details><summary>Method, limits and confounders</summary>

The trial measured early-2025 tools on large, mature open-source projects with developers who knew them well. It does not say how newer tools, newer developers or unfamiliar codebases fare. Developers' own estimates pointed the other way from the measurement, so self-reports are a weak guide.

</details>

<details><summary>Small A/B test</summary>

For two to four weeks, assign each eligible task at random to AI-allowed or AI-disallowed. Record wall-clock time to merged change, review rework and the developer's own estimate of time saved. Compare the measured difference with the estimated one before changing team practice.

</details>

<details><summary>Sources</summary>

- S-0001: [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://arxiv.org/abs/2507.09089) (v2, first submitted 2025-07-12, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261220171845/https://arxiv.org/abs/2507.09089); sha256:aa528409853e12dd0b8cbdd0e8f6c619d3ccff21c60fa2b5100d5b40b1db80f8)

</details>
