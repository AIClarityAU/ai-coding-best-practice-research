<details><summary>Metadata</summary>

```yaml
id: F-0005
title: "The length of task agents can finish is growing; re-check task sizing periodically"
takeaway: "An independent evaluator reports that the length of software task frontier models complete at 50% success has doubled about every seven months since 2019."
topic: evals
status: current
verdict: watch
evidence_level: E2
direction: positive
practical_value: 2
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0008]
independent_sources: 1
vendor_only: false
replicated: false
controlled: false
public_harness: false
disclosed_methodology: true
tool_vendors: []
supersedes: []
superseded_by: []
retired_reason:
vocabulary_version: 1
decision_points: [project-start]
applies_when: "A team decides how large a task to hand to an agent in one go."
not_when: "Tasks are already sized from the team's own measured success rates."
prerequisites: []
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# The length of task agents can finish is growing; re-check task sizing periodically

**Verdict: watch.** An independent evaluator reports that the length of software task frontier models complete at 50% success has doubled about every seven months since 2019. [S-0008]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| 50% time horizon around 50 minutes for Claude 3.7 Sonnet [S-0008] | Human expert completion time | RE-Bench, HCAST and 66 shorter tasks [S-0008] | E2 |

<details><summary>Claims and proof</summary>

- Claude 3.7 Sonnet had a 50% time horizon of around 50 minutes on tasks timed with human experts [S-0008]. Quote (Abstract): "We first timed humans with relevant domain expertise on a combination of RE-Bench, HCAST, and 66 novel shorter tasks. On these tasks, current frontier AI models such as Claude 3.7 Sonnet have a 50% time horizon of around 50 minutes."
- The authors report that the frontier 50% time horizon has doubled about every seven months since 2019, possibly faster in 2024 [S-0008]. Quote (Abstract): "Furthermore, frontier AI time horizon has been doubling approximately every seven months since 2019, though the trend may have accelerated in 2024."

</details>

<details><summary>Method, limits and confounders</summary>

A 50% horizon means half of such tasks fail [S-0008]. The tasks are research and software tasks timed by humans, not a team's own work. A trend fitted to past models is not a forecast.

</details>

<details><summary>Sources</summary>

- S-0008: [Measuring AI Ability to Complete Long Software Tasks](https://arxiv.org/abs/2503.14499) (v4, first submitted 2025-03-18, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261219190815/https://arxiv.org/abs/2503.14499); sha256:d07df503a2b52c6d843f8b2fc241304ac302203bc85db8e8f8edc1e2b03aa09a)

</details>
