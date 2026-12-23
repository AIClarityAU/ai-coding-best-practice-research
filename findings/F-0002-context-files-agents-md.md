<details><summary>Metadata</summary>

```yaml
id: F-0002
title: "Repository context files (AGENTS.md style): keep them to non-standard instructions"
takeaway: "One study found repository context files did not generally raise agent task success and raised cost; instructions in them were followed, repository overviews did not help."
topic: context
status: current
verdict: test
evidence_level: E2
direction: "null"
practical_value: 4
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0002]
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
decision_points: [harness-config, project-start]
applies_when: "A repository has, or is about to add, a context file for coding agents with general overviews of the codebase."
not_when: "The context file only lists non-standard conventions or commands the agent cannot infer."
prerequisites: [a set of past tasks to replay with and without the file]
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# Repository context files (AGENTS.md style): keep them to non-standard instructions

**Verdict: test.** One study found repository context files did not generally raise agent task success and raised cost; instructions in them were followed, repository overviews did not help. [S-0002]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| No general gain in task success; inference cost over 20% higher [S-0002] | No context file | SWE-bench tasks plus a new issue set (count not in abstract) [S-0002] | E2 |

<details><summary>Claims and proof</summary>

- Providing context files did not generally improve task success rates and raised inference cost by over 20% on average, compared with no context file [S-0002]. Quote (Abstract): "we find that providing context files does not generally improve task success rates, while increasing inference cost by over 20% on average."
- Agents followed instructions in context files, but repository overviews did not help [S-0002]. Quote (Abstract): "we find that while instructions in the context files are well followed by coding agents, repository overviews, although popular and recommended by model providers, are not helpful."

</details>

<details><summary>Method, limits and confounders</summary>

One research group, one study. The abstract does not state whether the harness is public, so the finding is recorded at the disclosed-methodology level. The result held across models, agents and both generated and developer-written files, per the authors.

</details>

<details><summary>Small A/B test</summary>

Replay a fixed set of recent tasks twice: once with the current context file and once with only its non-standard instructions kept. Compare task success, review rework and token cost.

</details>

<details><summary>Sources</summary>

- S-0002: [Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?](https://arxiv.org/abs/2602.11988) (v3, first submitted 2026-02-12, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261219152112/https://arxiv.org/abs/2602.11988); sha256:3a3ef57b3a229724776b6f3c882be95649d651345263c3a2605df15644aa00c5)

</details>
