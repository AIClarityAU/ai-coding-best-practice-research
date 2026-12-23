<details><summary>Metadata</summary>

```yaml
id: F-0019
title: "A fixed localise-repair-validate pipeline matched agent scaffolds at lower cost"
takeaway: "Agentless, a fixed three-step pipeline with no autonomous agent loop, resolved 32% of SWE-bench Lite at $0.70 per task, ahead of the open-source agents it compared with."
topic: frameworks
status: current
verdict: test
evidence_level: E3
direction: positive
practical_value: 3
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0043]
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
applies_when: "A team is building automated bug fixing and considering a full autonomous agent."
not_when: "Tasks need open-ended exploration that a fixed pipeline cannot express."
prerequisites: [an evaluation set of past issues with tests]
effort: medium
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# A fixed localise-repair-validate pipeline matched agent scaffolds at lower cost

**Verdict: test.** Agentless, a fixed three-step pipeline with no autonomous agent loop, resolved 32% of SWE-bench Lite at $0.70 per task, ahead of the open-source agents it compared with. [S-0043]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| 32.00% resolved at $0.70 average [S-0043] | SWE-agent 23.00% at $1.62 with Claude 3.5 Sonnet [S-0043] | SWE-bench Lite, 300 problems [S-0043] | E3 |

<details><summary>Claims and proof</summary>

- Agentless resolved 96 of 300 SWE-bench Lite problems (32.00%) at an average cost of $0.70, the highest resolve rate among the open-source approaches compared [S-0043]. Quote (Section 5.1): "Compared with all open-source approaches, Agentless is able to achieve the highest performance of 32.00% (96 / 300) on SWE-bench Lite. Additionally, Agentless only costs on average $0.70, which is less than most prior agent-based approaches."
- In the same Table 1, SWE-agent resolved 55 of 300 (18.33%) with GPT-4o at an average cost of $2.53 and 69 of 300 (23.00%) with Claude 3.5 Sonnet at $1.62 [S-0043]. Quote (Table 1, SWE-agent rows): "Claude 3.5 S 69 (23.00%) $1.62 521,208 40.7% 54.3% 72.0% GPT-4o 55 (18.33%) $2.53 498,346"
- On SWE-bench Verified (500 problems) Agentless solved 194 (38.80%) [S-0043]. Quote (Section 6.3): "Similar to the results on SWE-bench Lite, Agentless maintains its strong performance and is able to solve 194 out of 500 problems (38.80%)."

</details>

<details><summary>Method, limits and confounders</summary>

Harness and data are public (E3). Baseline numbers were taken from the leaderboard or each tool's paper, not rerun under identical conditions; the authors note possible leakage of SWE-bench patches into model training. Models and baselines are from 2024. Closed-source systems scored higher on the same benchmark.

</details>

<details><summary>Small A/B test</summary>

Build the simplest fixed pipeline for one class of tickets (locate, patch, run tests) and compare it with your agent on the same tickets for resolve rate and cost.

</details>

<details><summary>Sources</summary>

- S-0043: [Agentless: Demystifying LLM-based Software Engineering Agents](https://arxiv.org/html/2407.01489v2) (University of Illinois Urbana-Champaign; preprint; v2, published 2024-10, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261216171037/https://arxiv.org/html/2407.01489v2); sha256:f883c0dc922cd907506c33b4cb404cb03390ac8b8015afe8ea4e6ee4ec6739c2)

</details>
