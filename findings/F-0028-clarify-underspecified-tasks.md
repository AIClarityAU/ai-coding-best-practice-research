<details><summary>Metadata</summary>

```yaml
id: F-0028
title: "Underspecified tasks are a main failure cause; letting the agent ask clarifying questions helped"
takeaway: "On an underspecified variant of SWE-bench, letting models ask questions gave up to 74% more performance, though models struggled to spot underspecified tasks; another benchmark found implicit requirements the main bottleneck."
topic: planning
status: current
verdict: test
evidence_level: E3
direction: positive
practical_value: 4
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0060, S-0061]
independent_sources: 2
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
decision_points: [project-start, harness-config]
applies_when: "Tickets handed to agents are short or leave requirements implicit."
not_when: "Tasks come with complete written acceptance criteria."
prerequisites: [someone available to answer the agent's questions]
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# Underspecified tasks are a main failure cause; letting the agent ask clarifying questions helped

**Verdict: test.** On an underspecified variant of SWE-bench, letting models ask questions gave up to 74% more performance, though models struggled to spot underspecified tasks; another benchmark found implicit requirements the main bottleneck. [S-0060, S-0061]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| Up to 74% gain from interaction [S-0060] | Non-interactive setting | Underspecified SWE-bench Verified tasks [S-0060] | E3 |
| Implicit requirements the bottleneck in 24.5% to 46.0% of runs [S-0061] | Other failure causes | 163 tasks, 31 repositories [S-0061] | E3 |

<details><summary>Claims and proof</summary>

- The authors report that models struggle to distinguish well-specified from underspecified instructions, but interacting on underspecified inputs improved performance by up to 74% over non-interactive settings [S-0060]. Quote (Abstract): "Our findings reveal that models struggle to distinguish between well-specified and underspecified instructions. However, when models interact for underspecified inputs, they effectively obtain vital information from the user leading to significant improvements in performance, up to 74% over the non-interactive settings"
- SWE-RPG comprises 163 tasks from 31 Python and Java repositories, including 113 bug fixes and 50 feature additions [S-0061]. Quote (Abstract): "SWE-RPG comprises 163 tasks from 31 Python and Java repositories, including 113 bug fixes and 50 feature additions."
- The evaluated coding agents achieved an average resolved rate of only 31.5% on SWE-RPG [S-0061]. Quote (Abstract): "Results show that the evaluated popular coding agents still struggle to implement user requests in existing repositories, achieving an average resolved rate of only 31.5% on SWE-RPG."
- Implicit requirement recovery was identified as the main bottleneck, accounting for 24.5% to 46.0% of agent runs [S-0061]. Quote (Abstract): "Intermediate-GT diagnosis further identifies implicit requirement recovery as the main bottleneck, accounting for 24.5%--46.0% of agent runs."

</details>

<details><summary>Method, limits and confounders</summary>

Both use public benchmarks (E3) and are read from abstract pages. The 74% is the best case across models, not an average [S-0060], and the user answering questions is simulated. The bottleneck figure is a retrospective diagnosis against reference requirements the authors wrote. Two independent studies at E3 would allow adopt under the ladder; the verdict is test because neither measures a team workflow.

</details>

<details><summary>Small A/B test</summary>

For two weeks, instruct the agent to list its open questions before coding on half of incoming tickets. Compare first-pass acceptance and rework with the other half.

</details>

<details><summary>Sources</summary>

- S-0060: [Ambig-SWE: Interactive Agents to Overcome Underspecificity in Software Engineering](https://arxiv.org/abs/2502.13069) (Carnegie Mellon University (ICLR 2026); paper; v3, published 2025-02-18, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261127001020/https://arxiv.org/abs/2502.13069); sha256:19de9e8df7101c842ef881e35b42fa3081eb20a11593cb781c5fe87f317b90a3)
- S-0061: [A Unified Issue Resolution Benchmark for Requirement Clarification, Planning, and Code Generation for Coding Agents](https://arxiv.org/abs/2608.09072) (Singapore Management University and co-authors; preprint; v1, published 2026-08-10, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261118185126/https://arxiv.org/abs/2608.09072); sha256:2be1b78b2f1f79e66231bf107b5796eefe4db34e41bf7f945aafb1087acf37d3)

</details>
