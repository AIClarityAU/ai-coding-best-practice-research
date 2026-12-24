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
sources: [S-0001, S-0029]
independent_sources: 2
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
amendments:
  - "2026-12-23: METR follow-up with 57 developers added; METR calls its own new estimates an unreliable signal because developers withheld tasks."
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
- In METR's later follow-up, the raw estimate for the subset of original developers who returned was a speedup of -18%, with a confidence interval between -38% and +9%, as labelled by METR. [S-0029]. Quote (Results paragraph near the top of the post): "For the subset of the original developers who participated in the later study, we now estimate a speedup of -18% with a confidence interval between -38% and +9%."
- In the same follow-up, the estimated speedup among newly recruited developers was -4%, with a confidence interval between -15% and +9%, as labelled by METR. [S-0029]. Quote (Results paragraph near the top of the post): "Among newly-recruited developers the estimated speedup is -4%, with a confidence interval between -15% and +9%."
- METR's follow-up dataset covers 57 developers across 143 repositories and more than 800 tasks, and 10 of the developers are from the original study. [S-0029]. Quote (Section: Details of the productivity study): "We have data from 57 developers, across 143 repos, and 800+ tasks. 10 of these developers are from the original study"
- METR reports that when surveyed, 30% to 50% of developers said they withheld some tasks because they did not want to do them without AI, which METR says means the study is systematically missing tasks with high expected uplift. [S-0029]. Quote (Section: Wider adoption of AI has made it more difficult to measure task-level productivity): "When surveyed, 30% to 50% of developers told us that they were choosing not to submit some tasks because they did not want to do them without AI. This implies we are systematically missing tasks which have high expected uplift from AI."

</details>

<details><summary>Method, limits and confounders</summary>

The trial measured early-2025 tools on large, mature open-source projects with developers who knew them well. It does not say how newer tools, newer developers or unfamiliar codebases fare. Developers' own estimates pointed the other way from the measurement, so self-reports are a weak guide.

Amendment 2026-12-23: METR's later study changed the design and recruited new developers [S-0029]. Its point estimates moved towards a speed-up but every confidence interval includes zero, and METR says developers withheld tasks they did not want to do without AI, so the new figures do not overturn the original result; METR is redesigning the experiment. The verdict stays test.

</details>

<details><summary>Small A/B test</summary>

For two to four weeks, assign each eligible task at random to AI-allowed or AI-disallowed. Record wall-clock time to merged change, review rework and the developer's own estimate of time saved. Compare the measured difference with the estimated one before changing team practice.

</details>

<details><summary>Sources</summary>

- S-0001: [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://arxiv.org/abs/2507.09089) (v2, first submitted 2025-07-12, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261220171845/https://arxiv.org/abs/2507.09089); sha256:aa528409853e12dd0b8cbdd0e8f6c619d3ccff21c60fa2b5100d5b40b1db80f8)
- S-0029: [We are Changing our Developer Productivity Experiment Design](https://metr.org/blog/2026-02-24-uplift-update/) (METR; blog; published 2026-02-24, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261221025548/https://metr.org/blog/2026-02-24-uplift-update/); sha256:69bcc8a9b6c4749cef6202c3b47910115968b3c8f586b14d637a018753220ba4)

</details>
