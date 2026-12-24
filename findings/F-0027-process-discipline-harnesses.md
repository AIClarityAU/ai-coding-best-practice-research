<details><summary>Metadata</summary>

```yaml
id: F-0027
title: "Process-discipline harnesses raised process scores and correctness on their authors' benchmark"
takeaway: "A new benchmark of planning, verification and recovery discipline reports that structured process harnesses raised process scores by 41% and outcome correctness by 17% over baseline assistants. Authors' own benchmark, not yet replicated."
topic: methodology
status: current
verdict: watch
evidence_level: E3
direction: positive
practical_value: 2
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0059]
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
applies_when: "A team is considering a harness or skill pack that enforces planning, verification and recovery steps."
not_when: "The team has its own measured outcomes for such a harness."
prerequisites: []
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# Process-discipline harnesses raised process scores and correctness on their authors' benchmark

**Verdict: watch.** A new benchmark of planning, verification and recovery discipline reports that structured process harnesses raised process scores by 41% and outcome correctness by 17% over baseline assistants. Authors' own benchmark, not yet replicated. [S-0059]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| Correctness up 17% [S-0059] | Baseline coding assistants without the harness | 30 tasks [S-0059] | E3 |

<details><summary>Claims and proof</summary>

- In the authors' with and without comparison, structured process discipline improved process quality scores by an average of 41% and raised downstream outcome correctness by 17% [S-0059]. Quote (Abstract): "Our results show that structured process discipline not only improves process quality scores by an average of 41% but also raises downstream outcome correctness by 17%"
- The benchmark has 30 tasks across five categories, including Plan-Then-Build [S-0059]. Quote (Abstract): "We curate a suite of 30 tasks spanning five categories - Plan-Then-Build"

</details>

<details><summary>Method, limits and confounders</summary>

Read from the abstract page. The authors built the benchmark and its scoring; whether they also built any harness tested is not stated on the page. The benchmark and rubrics are released openly. The 17% is not stated as absolute or relative on the abstract page [S-0059].

</details>

<details><summary>Small A/B test</summary>

Enable the harness on half of a week's agent tasks. Compare first-pass test success, rework and tokens with the other half.

</details>

<details><summary>Sources</summary>

- S-0059: [RigorBench: Benchmarking Engineering Process Discipline in Autonomous AI Coding Agents](https://arxiv.org/abs/2606.22678) (Authors listed on the arXiv page; preprint; v2, published 2026-06-21, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261223040656/https://arxiv.org/abs/2606.22678); sha256:456202e4e7e19eae85df572f14b880b5a3193b72bad5b8c981092c8f460f1579)

</details>
