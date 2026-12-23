<details><summary>Metadata</summary>

```yaml
id: F-0004
title: "Multi-agent setups: expect named failure modes, not automatic gains"
takeaway: "A public taxonomy of multi-agent failures, built from annotated traces, groups them into system design, inter-agent misalignment and task verification; the authors say gains on benchmarks are often minimal."
topic: orchestration
status: current
verdict: watch
evidence_level: E3
direction: negative
practical_value: 2
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0007]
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
vocabulary_version: 1
decision_points: [harness-config]
applies_when: "A team is moving from a single coding agent to several cooperating agents."
not_when: "A single agent already meets the team's needs."
prerequisites: []
effort: medium
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# Multi-agent setups: expect named failure modes, not automatic gains

**Verdict: watch.** A public taxonomy of multi-agent failures, built from annotated traces, groups them into system design, inter-agent misalignment and task verification; the authors say gains on benchmarks are often minimal. [S-0007]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| 14 failure modes in 3 categories [S-0007] | None (descriptive taxonomy) | 1600+ traces, 7 frameworks [S-0007] | E3 |

<details><summary>Claims and proof</summary>

- The authors state that multi-agent systems often show minimal performance gains on popular benchmarks [S-0007]. Quote (Abstract): "Despite enthusiasm for Multi-Agent LLM Systems (MAS), their performance gains on popular benchmarks are often minimal."
- A taxonomy built from 150 traces, with inter-annotator agreement of kappa = 0.88, names 14 failure modes in 3 categories: system design, inter-agent misalignment and task verification [S-0007]. Quote (Abstract): "We develop MAST through rigorous analysis of 150 traces, guided closely by expert human annotators and validated by high inter-annotator agreement (kappa = 0.88). This process identifies 14 unique modes, clustered into 3 categories: (i) system design issues, (ii) inter-agent misalignment, and (iii) task verification."
- The authors released a dataset of more than 1600 annotated traces from 7 multi-agent frameworks [S-0007]. Quote (Abstract): "We introduce MAST-Data, a comprehensive dataset of 1600+ annotated traces collected across 7 popular MAS frameworks."

</details>

<details><summary>Method, limits and confounders</summary>

The taxonomy describes how multi-agent systems fail; it does not measure whether multi-agent beats single-agent setups for coding. The statement about minimal gains is the authors' framing in the abstract.

</details>

<details><summary>Sources</summary>

- S-0007: [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) (v3, first submitted 2025-03-17, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261219132952/https://arxiv.org/abs/2503.13657); sha256:8961e25a1530a2db466d73e84eaa9afd896f63d7a67dd89f5980ecfe12731a12)

</details>
