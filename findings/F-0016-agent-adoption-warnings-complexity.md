<details><summary>Metadata</summary>

```yaml
id: F-0016
title: "After adopting coding agents, warnings and code complexity rise while velocity gains fade"
takeaway: "Two difference-in-differences studies of open-source repositories found a short velocity boost after agent or Cursor adoption that faded within months, while static-analysis warnings and complexity stayed higher."
topic: verification
status: current
verdict: test
evidence_level: E2
direction: negative
practical_value: 4
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0036, S-0037]
independent_sources: 2
vendor_only: false
replicated: false
controlled: false
public_harness: false
disclosed_methodology: true
tool_vendors: [Cursor, Anysphere]
supersedes: []
superseded_by: []
retired_reason:
vocabulary_version: 2
decision_points: [ci-setup, review-process]
applies_when: "A team is adopting an AI IDE or autonomous agent and has no static-analysis or complexity gate in CI."
not_when: "Static analysis and complexity budgets already block merges."
prerequisites: [a static analyser that runs in CI]
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# After adopting coding agents, warnings and code complexity rise while velocity gains fade

**Verdict: test.** Two difference-in-differences studies of open-source repositories found a short velocity boost after agent or Cursor adoption that faded within months, while static-analysis warnings and complexity stayed higher. [S-0036, S-0037]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| Warnings up 30.3%, complexity up 41.6% [S-0036] | Matched repositories that never adopted Cursor | 806 adopting repositories [S-0036] | E2 |
| Warnings up about 18%, cognitive complexity up about 39% [S-0037] | Matched controls | Repositories adopting agents [S-0037] | E2 |

<details><summary>Claims and proof</summary>

- In GitHub projects that adopted Cursor, compared with matched non-adopting projects, the models estimate commits rose 55.4% in the first month and 14.5% in the second, and lines added rose 281.3% and 48.4% respectively. [S-0036]. Quote (Section 4.1.1, Development Velocity): "The models estimate a 55.4% increase in commits in the first month, a 14.5% increase in commits in the second month, a 281.3% increase in lines added in the first month, and a 48.4% increase in lines added in the second month, respectively."
- The same study reports 3-5x increases in lines added in the first adoption month, with the gains dissipating after two months. [S-0036]. Quote (Section 1, Introduction): "Projects experience 3-5x increases in lines added in the first adoption month, but gains dissipate after two months."
- On average after Cursor adoption, static analysis warnings increased by 30.3% and code complexity by 41.6% relative to matched controls. [S-0036]. Quote (Section 4.1.2, Software Quality): "On average (Table 2), static analysis warnings increase significantly by 30.3%, and code complexity increases by 41.6%."
- In open-source repositories adopting autonomous coding agents, static-analysis warnings rose by roughly 18% and cognitive complexity by roughly 39% relative to matched controls, even where velocity advantages faded. [S-0037]. Quote (Abstract): "In contrast, quality risks are persistent across settings, with static-analysis warnings and cognitive complexity rising by roughly 18% and 39%, indicating sustained agent-induced technical debt even when velocity advantages fade."

</details>

<details><summary>Method, limits and confounders</summary>

Both CMU studies are observational staggered difference-in-differences on public GitHub repositories, not randomised; adoption is inferred from committed configuration files or a first agent pull request. The Cursor paper reports two different complexity figures in different sections: the 41.6% here is from its main results and table, while its discussion cites about 25% [S-0036]. A vendor report on code duplication was screened out because its page offers no https copy and does not say how it attributes code to AI.

</details>

<details><summary>Small A/B test</summary>

Add a static-analysis and complexity gate to CI on one repository where agents are used and leave a comparable repository without it. Compare warnings per thousand lines and review rework over two months.

</details>

<details><summary>Sources</summary>

- S-0036: [Speed at the Cost of Quality: How Cursor AI Increases Short-Term Velocity and Long-Term Complexity in Open-Source Projects](https://arxiv.org/html/2511.04427v3) (Carnegie Mellon University; preprint; v3, published 2025-11, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261209042427/https://arxiv.org/html/2511.04427v3); sha256:1f81060d44b133b5fddeffcf0ecedaf5181fa8855f51af86f714b0ce2bac4546)
- S-0037: [AI IDEs or Autonomous Agents? Measuring the Impact of Coding Agents on Software Development](https://arxiv.org/html/2601.13597v2) (Carnegie Mellon University; preprint; v2, published 2026-01, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20260820173833/https://arxiv.org/html/2601.13597v2); sha256:98e818a6b2a0b19c737883887f323a8feff3593c17c20de81037bcb884275b10)

</details>
