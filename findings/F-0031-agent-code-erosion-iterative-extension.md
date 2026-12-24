<details><summary>Metadata</summary>

```yaml
id: F-0031
title: "Agent code grew more verbose and more eroded as agents extended their own solutions over successive changes"
takeaway: "On a benchmark where agents extend their own code through changing specifications, structural erosion and verbosity rose in most runs, and quality instructions lowered the starting level without slowing the decline."
topic: evals
status: current
verdict: test
evidence_level: E3
direction: negative
practical_value: 4
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0068]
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
decision_points: [review-process, ci-setup]
applies_when: "Agents extend the same code over many successive changes and nobody inspects structure between changes."
not_when: "Each agent task is a one-off change that a human reviews and restructures before the next."
prerequisites: [a code complexity or duplication metric run in CI]
effort: medium
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# Agent code grew more verbose and more eroded as agents extended their own solutions over successive changes

**Verdict: test.** On a benchmark where agents extend their own code through changing specifications, structural erosion and verbosity rose in most runs, and quality instructions lowered the starting level without slowing the decline. [S-0068]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| Structural erosion rose in 77% of runs and verbosity in 75.5% [S-0068] | 473 open-source Python repositories [S-0068] | 36 problems, 196 checkpoints, 15 agents [S-0068] | E3 |

<details><summary>Claims and proof</summary>

- The benchmark has 36 problems and 196 checkpoints in which agents repeatedly extend their own solutions [S-0068]. Quote (Abstract): "a benchmark of 36 problems and 196 checkpoints where agents repeatedly extend their own solutions."
- Of 15 coding agents evaluated, none fully solved any problem end to end, and the best agent passed 14.8% of checkpoints [S-0068]. Quote (Abstract): "Evaluating 15 coding agents across open and closed models, we find that no agent fully solves any problem end-to-end, and the best agent passes 14.8% of checkpoints."
- Structural erosion rose in 77% of trajectories and verbosity in 75.5% [S-0068]. Quote (Abstract): "Quality degrades across checkpoints, with structural erosion rising in 77% of trajectories and verbosity in 75.5%."
- Compared with 473 open-source Python repositories, agent code was 2.3 times more verbose and 2.0 times more eroded, and the human repositories degraded less often and by smaller margins [S-0068]. Quote (Abstract): "Compared to 473 open-source Python repositories, agent code is 2.3x more verbose and 2.0x more eroded, and the human repositories degrade less often and by smaller margins across their git histories."
- Explicit quality guidance reduced initial verbosity and erosion by up to a third without affecting degradation rates [S-0068]. Quote (Abstract): "Explicit quality guidance reduces initial verbosity and erosion by up to a third, without affecting degradation rates."

</details>

<details><summary>Method, limits and confounders</summary>

The benchmark is public, with code and leaderboards released by its authors. Its tasks are built so that the agent chooses its own internal structure, so the measures of erosion and verbosity are the authors' own definitions. Only the abstract was read for this entry. The comparison with human repositories is across different code bases, not the same tasks, so it shows a difference in degradation, not a controlled cause.

</details>

<details><summary>Small A/B test</summary>

On a service you maintain, add one complexity or duplication measure to CI. Run the same agent for ten successive feature requests with and without a prompt about code quality. Compare the measure after each request and the share of requests that pass review the first time.

</details>

<details><summary>Sources</summary>

- S-0068: [SlopCodeBench: Benchmarking How Coding Agents Degrade Over Long-Horizon Iterative Tasks](https://arxiv.org/abs/2603.24755) (Authors listed on the arXiv page (not a tool vendor); paper; v2, published 2026-03-25, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261221151447/https://arxiv.org/abs/2603.24755); sha256:7f6280d78e99bcd44081ea315ccf0f65f07bcf0bf5018e555b6a2bba6d019515)

</details>
