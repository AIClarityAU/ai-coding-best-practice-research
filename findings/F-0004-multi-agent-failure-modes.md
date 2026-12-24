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
sources: [S-0007, S-0051, S-0052]
independent_sources: 2
vendor_only: false
replicated: false
controlled: false
public_harness: true
disclosed_methodology: true
tool_vendors: [Anthropic]
supersedes: []
superseded_by: []
retired_reason:
vocabulary_version: 1
decision_points: [harness-config]
applies_when: "A team is moving from a single coding agent to several cooperating agents."
not_when: "A single agent already meets the team's needs."
prerequisites: []
effort: medium
amendments:
  - "2026-12-23: Added a manager-worker experiment on SWE-bench Lite and a vendor-run multi-agent research system report."
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
> **Includes vendor-run evidence** (S-0052 by Anthropic): produced by the vendor of the tool assessed, and not counted as an independent source.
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
- On SWE-bench Lite, a strong manager model directing a weak worker model resolved 62% against 60% for a strong single agent, at a fraction of the strong-model token usage [S-0051]. Quote (Abstract, finding 1): "a strong manager directing a weak worker (62%) matches a strong single agent (60%) at a fraction of the strong-model token usage"
- On SWE-bench Lite, a weak manager directing a weak worker resolved 42% against 44% for the weak agent alone [S-0051]. Quote (Abstract, finding 2): "a weak manager directing a weak worker (42%) performs worse than the weak agent alone (44%)"
- The vendor reports that a multi-agent system with Claude Opus 4 as lead and Claude Sonnet 4 subagents outperformed single-agent Claude Opus 4 by 90.2% on its internal research eval (research tasks, not coding; vendor-run) [S-0052]. Quote (Introduction to Benefits section): "a multi-agent system with Claude Opus 4 as the lead agent and Claude Sonnet 4 subagents outperformed single-agent Claude Opus 4 by 90.2% on our internal research eval."
- The vendor reports that agents typically use about 4x more tokens than chat interactions and multi-agent systems about 15x more tokens than chats [S-0052]. Quote (Benefits section): "agents typically use about 4× more tokens than chat interactions, and multi-agent systems use about 15× more tokens than chats."

</details>

<details><summary>Method, limits and confounders</summary>

The taxonomy describes how multi-agent systems fail; it does not measure whether multi-agent beats single-agent setups for coding. The statement about minimal gains is the authors' framing in the abstract.

</details>

<details><summary>Sources</summary>

- S-0007: [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) (v3, first submitted 2025-03-17, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261219132952/https://arxiv.org/abs/2503.13657); sha256:8961e25a1530a2db466d73e84eaa9afd896f63d7a67dd89f5980ecfe12731a12)
- S-0051: [Can AI Models Direct Each Other? Organizational Structure as a Probe into Training Limitations](https://arxiv.org/abs/2603.26458) (Single author (no organisation stated); preprint; v1, published 2026-03-27, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261203180819/https://arxiv.org/abs/2603.26458); sha256:1a963dce72f88304038fbcd59488777d6ca1f1e2353d981dbb294446310ca5c6)
- S-0052: [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) (Anthropic; blog; **vendor-run** published 2025-06-13, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261019054922/https://www.anthropic.com/engineering/multi-agent-research-system); sha256:48beeb601c0da4f8332139515c540910e731a963a6ba54b1daf64bc2f518a651)

</details>
