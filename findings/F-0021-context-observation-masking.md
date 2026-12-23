<details><summary>Metadata</summary>

```yaml
id: F-0021
title: "Masking old tool output roughly halved agent cost at a similar solve rate"
takeaway: "On SWE-bench Verified, replacing old tool observations with placeholders cut agent cost by about half at a similar solve rate for most models, matching LLM summarisation; one model lost solve rate."
topic: context
status: current
verdict: test
evidence_level: E3
direction: positive
practical_value: 4
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0047, S-0048]
independent_sources: 1
vendor_only: false
replicated: false
controlled: false
public_harness: true
disclosed_methodology: true
tool_vendors: [Anthropic]
supersedes: []
superseded_by: []
retired_reason:
vocabulary_version: 2
decision_points: [harness-config]
applies_when: "Agent runs are long and token cost is dominated by accumulated tool output."
not_when: "Runs are short, or the model needs to re-read earlier output verbatim."
prerequisites: [control over the agent's context handling]
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
> **Includes vendor-run evidence** (S-0048 by Anthropic): produced by the vendor of the tool assessed, and not counted as an independent source.
<!-- END GENERATED BANNERS -->
# Masking old tool output roughly halved agent cost at a similar solve rate

**Verdict: test.** On SWE-bench Verified, replacing old tool observations with placeholders cut agent cost by about half at a similar solve rate for most models, matching LLM summarisation; one model lost solve rate. [S-0047, S-0048]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| 52% cheaper, solve rate up 2.6% relative [S-0047] | Raw agent keeping all observations | SWE-bench Verified, Qwen3-Coder 480B [S-0047] | E3 |
| 36.4% vs 40.4% solved [S-0047] | Raw agent | Gemini 2.5 Flash, thinking mode [S-0047] | E3 |

<details><summary>Claims and proof</summary>

- With Qwen3-Coder 480B, the authors report observation masking was 52% cheaper than the raw agent baseline and improved the solve rate by 2.6% [S-0047]. Quote (Section 1, Introduction): "With Qwen3-Coder 480B [27, 8], the best-performing model in our experiments, Observation Masking is not only 52% cheaper than the Raw Agent baseline but also improves on the solve rate by 2.6 %."
- With Gemini 2.5 Flash in thinking mode, observation masking solved 36.4% against 40.4% for the raw agent (-9.9%, marked significant) at $0.24 against $0.56 per instance [S-0047]. Quote (Table 1, Gemini 2.5 Flash (thinking) rows): "Gemini 2.5 Flash (thinking) Raw Agent 40.4 ±4.3\pm 4.3 0.56 ±0.10\pm 0.10 Observation Masking 36.4 ±4.2\pm 4.2 (-9.9%)† 0.24 ±0.04\pm 0.04"
- Observation masking had the lowest cost per instance in four of the five model configurations tested [S-0047]. Quote (Section 4.2): "in four out of five experimental setups Observation Masking yielded the lowest cost per instance."
- The vendor reports that on an internal agentic-search evaluation, combining its memory tool with context editing improved performance by 39% over baseline and context editing alone by 29%; the baseline and sample size are not stated (vendor-run) [S-0048]. Quote (Performance improvements section): "combining the memory tool with context editing improved performance by 39% over baseline. Context editing alone delivered a 29% improvement."
- The vendor reports that in a 100-turn web search evaluation context editing reduced token consumption by 84% and let agents finish workflows that would otherwise fail from context exhaustion (vendor-run, web search rather than coding) [S-0048]. Quote (Performance improvements section): "In a 100-turn web search evaluation, context editing enabled agents to complete workflows that would otherwise fail due to context exhaustion—while reducing token consumption by 84%."

</details>

<details><summary>Method, limits and confounders</summary>

The study uses the public SWE-agent harness and SWE-bench Verified (E3) across five model configurations, but one scaffold for its main results; masking windows were tuned by the authors. The introduction's 2.6% is a relative gain; the table shows about 1.4 points [S-0047]. The vendor post is about its own product, on search tasks rather than coding, with no stated baseline or sample size.

</details>

<details><summary>Small A/B test</summary>

On one agent workflow, keep the last few tool outputs in full and replace older ones with a one-line placeholder. Compare solve rate and tokens on twenty tasks against the unmodified run.

</details>

<details><summary>Sources</summary>

- S-0047: [The Complexity Trap: Simple Observation Masking Is as Efficient as LLM Summarization for Agent Context Management](https://arxiv.org/html/2508.21433v3) (JetBrains Research; Technical University of Munich; preprint; v3, published 2025-10-27, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261125060424/https://arxiv.org/html/2508.21433v3); sha256:0039edb315fbf548b35b933ab054525abe4038299c134f05e256bd0c364d7069)
- S-0048: [Managing context on the Claude Developer Platform](https://claude.com/blog/context-management) (Anthropic; blog; **vendor-run** published 2025-09-29, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261003111150/https://claude.com/blog/context-management); sha256:518e8ea57f144d0a6c7aea26bbfff5e9d844b3237f4a78b87038b9e526f173d1)

</details>
