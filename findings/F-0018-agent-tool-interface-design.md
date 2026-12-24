<details><summary>Metadata</summary>

```yaml
id: F-0018
title: "Design the agent's tools: the agent-computer interface changed results for the same model"
takeaway: "In the SWE-agent study, a purpose-built agent-computer interface resolved 18% of SWE-bench Lite tasks against 11% for a shell-only agent with the same model; a vendor reports a minimal two-tool scaffold scored 49% on Verified."
topic: frameworks
status: current
verdict: test
evidence_level: E3
direction: positive
practical_value: 4
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0041, S-0042]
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
applies_when: "A team builds or configures custom tools (file editing, search, test running) for a coding agent."
not_when: "The team uses an off-the-shelf agent whose tools it cannot change."
prerequisites: [an evaluation set of the team's own tasks]
effort: medium
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
> **Includes vendor-run evidence** (S-0042 by Anthropic): produced by the vendor of the tool assessed, and not counted as an independent source.
<!-- END GENERATED BANNERS -->
# Design the agent's tools: the agent-computer interface changed results for the same model

**Verdict: test.** In the SWE-agent study, a purpose-built agent-computer interface resolved 18% of SWE-bench Lite tasks against 11% for a shell-only agent with the same model; a vendor reports a minimal two-tool scaffold scored 49% on Verified. [S-0041, S-0042]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| 18.00% resolved [S-0041] | 11.00% for a shell-only agent, same model [S-0041] | SWE-bench Lite, GPT-4 Turbo [S-0041] | E3 |

<details><summary>Claims and proof</summary>

- On SWE-bench Lite with GPT-4 Turbo, SWE-agent resolved 18.00% of tasks against 11.00% for a shell-only agent [S-0041]. Quote (Table 1 (Lite columns)): "Shell-only agent w/ GPT-4 Turbo - - 11.00 1.46 w/o Demonstration - - 7.33 0.79 SWE-agent w/ GPT-4 Turbo 12.47 1.59 18.00 1.67"
- The vendor reports that its upgraded Claude 3.5 Sonnet scored 49% on SWE-bench Verified, against 45% for the previous state of the art, using a scaffold of one prompt and two general purpose tools (vendor-run) [S-0042]. Quote (Closing paragraph): "The upgraded Claude 3.5 Sonnet achieved 49% on SWE-bench Verified, beating the previous state-of-the-art (45%), with a simple prompt and two general purpose tools."
- The vendor reports it made its edit tool always require an absolute path because the model could mix up relative paths after the agent moved out of the root directory; no measured effect of this change is given [S-0042]. Quote (Results section, tool design discussion): "For instance, sometimes models could mess up relative file paths after the agent had moved out of the root directory. To prevent this, we simply made the tool always require an absolute path."

</details>

<details><summary>Method, limits and confounders</summary>

The SWE-agent harness and data are public, which earns E3; the interface was tuned on a small development set for one model, and the models are of the 2024 generation, so the effect size may not carry to current models. The paper's introduction and its results table give different gaps over shell-only; this page uses the table. The vendor post describes its own scaffold and model and reports no ablation of its tool choices.

</details>

<details><summary>Small A/B test</summary>

On twenty of your own past tickets, run the same model with your current tools and with one change (for example, a structured edit tool or capped command output). Compare resolved tickets and tokens.

</details>

<details><summary>Sources</summary>

- S-0041: [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](https://arxiv.org/html/2405.15793) (Princeton University; preprint; v3, published 2024-11, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261017060747/https://arxiv.org/html/2405.15793); sha256:ddb7b2afc5170814101d02a7d9a7c6eabaf784ad312fa448568cbb542c142b67)
- S-0042: [Raising the bar on SWE-bench Verified with Claude 3.5 Sonnet](https://www.anthropic.com/engineering/swe-bench-sonnet) (Anthropic; blog; **vendor-run** published 2025-01-06, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261013164929/https://www.anthropic.com/engineering/swe-bench-sonnet); sha256:9c386b3df5a455026cc0ddc3f4db4456332b912d413730968600a3e00d14d02e)

</details>
