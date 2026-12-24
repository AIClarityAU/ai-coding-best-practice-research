<details><summary>Metadata</summary>

```yaml
id: F-0009
title: "Vendor telemetry reports more merged pull requests after coding-agent adoption, with no quality measure"
takeaway: "Four vendor-run analyses report more merged pull requests per engineer after agent or assistant adoption; none is randomised and merged PRs do not measure quality."
topic: tools
status: current
verdict: watch
evidence_level: E1
direction: positive
practical_value: 3
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0017, S-0018, S-0019, S-0020]
independent_sources: 0
vendor_only: true
replicated: false
controlled: false
public_harness: false
disclosed_methodology: true
tool_vendors: [Microsoft, GitHub, Cursor, Anthropic]
supersedes: []
superseded_by: []
retired_reason:
vocabulary_version: 2
decision_points: [harness-config]
applies_when: "A team is weighing a vendor's productivity figures when choosing or rolling out a coding agent."
not_when: "The team already measures its own throughput and quality before and after rollout."
prerequisites: [a baseline of the team's own merged-PR and defect rates]
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
> **Vendor-run evidence only** (S-0017 by Microsoft; S-0018 by Microsoft Cloud+AI; S-0019 by Cursor (Anysphere); S-0020 by Anthropic). Every source was produced by the vendor of the tool assessed. No independent source confirms it, so it cannot rank above E1.
<!-- END GENERATED BANNERS -->
# Vendor telemetry reports more merged pull requests after coding-agent adoption, with no quality measure

**Verdict: watch.** Four vendor-run analyses report more merged pull requests per engineer after agent or assistant adoption; none is randomised and merged PRs do not measure quality. [S-0017, S-0018, S-0019, S-0020]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| 40.5% more PRs in highest-usage weeks [S-0018] | Same engineers' zero-usage weeks | Microsoft engineers, one organisation [S-0018] | E1 |
| Merged PRs up 39% [S-0019] | Time trend in baseline organisations | Not stated on the page [S-0019] | E1 |

<details><summary>Claims and proof</summary>

- In a within-person fixed-effects comparison at Microsoft, the lift in merged PRs in weeks when an engineer used Copilot CLI was about 2.2 times the lift in weeks when they used Claude Code (p<0.0001), each measured against that same engineer's zero-tool weeks [S-0017]. Quote (Section 5.2.2, Results): "Overall, Copilot CLI adopters experienced about a 2.2×\times the lift of Claude Code adopters (p<0.0001p<0.0001),"
- In an observational within-engineer analysis at Microsoft, engineers are estimated to complete 40.5% more pull requests in their highest GitHub Copilot usage weeks than in their zero-usage weeks, holding measured development effort constant [S-0018]. Quote (Abstract): "Engineers are estimated to complete 40.5% more PRs in their highest GHCP usage weeks relative to their zero-usage weeks, holding measured development effort constant."
- The vendor reports that a study found the rate of merged PRs rose 39% relative to time trends in a baseline group, and that the PR revert rate did not change significantly [S-0019]. Quote (Impact on productivity section): "It found that the rate of merged PRs increased by 39% relative to time trends in the baseline group. Across other metrics, the study found that the PR revert rate did not significantly change and the bugfix rate slightly decreased."
- Anthropic reports a 67% increase in merged pull requests per engineer per day when it adopted Claude Code across its own Engineering organization, with no comparison group or confidence interval given on the page [S-0020]. Quote (Survey data section, productivity paragraph (parenthetical)): "This roughly corroborates the 67% increase in merged pull requests—i.e. successfully incorporated changes to code—per engineer per day we saw when we adopted Claude Code across our Engineering org."

</details>

<details><summary>Method, limits and confounders</summary>

All four sources were produced by the vendor of a tool they assess, so they are labelled vendor-run and none counts as independent. Every outcome is a count of merged pull requests, a throughput proxy that says nothing about defects, rework or review load. The Microsoft studies are observational (synthetic control and within-engineer fixed effects); adopters chose to adopt. The Cursor figure is the vendor's summary of a university study whose full text was not checked here. The Anthropic figure appears once, as a parenthetical, with no comparison group. Compare the independent difference-in-differences studies in F-0016, which found early velocity gains fade while warnings and complexity rise.

</details>

<details><summary>Small A/B test</summary>

Before rollout, record two months of merged PRs, reverts, escaped defects and review time per engineer. Roll the agent out to half the team for a month, then compare both halves on all four measures, not merged PRs alone.

</details>

<details><summary>Sources</summary>

- S-0017: [Adoption and Impact of Command-Line AI Coding Agents: A Study of Microsoft’s Early 2026 Rollout of Claude Code and GitHub Copilot CLI](https://arxiv.org/html/2607.01418v1) (Microsoft; preprint; **vendor-run** v1, published 2026-07-01, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261130220227/https://arxiv.org/html/2607.01418v1); sha256:aec8d4eb2ecfdfcc697eef0eb9e90af09206726105c1fec4b6527d74de834e59)
- S-0018: [GitHub Copilot and Developer Efficiency: An Observational Dose-Response Analysis](https://arxiv.org/abs/2606.00438) (Microsoft Cloud+AI; preprint; **vendor-run** v2, published 2026-05-30, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261102042159/https://arxiv.org/abs/2606.00438); sha256:c2e9fdeca178420452e6d505824ac9836e12deb1fcf29d22c8411412811d794a)
- S-0019: [The productivity impact of coding agents](https://cursor.com/blog/productivity) (Cursor (Anysphere); blog; **vendor-run** published 2025-11-11, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20260824213249/https://cursor.com/blog/productivity); sha256:e470315636ad87450563db9c4fa161b4c08963ffa51fb7ad2f2868c3b506d316)
- S-0020: [How AI is transforming work at Anthropic](https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic) (Anthropic; vendor-report; **vendor-run** published 2025-12-02, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261221151006/https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic); sha256:42af0c1e089ea1e1bf8faedffb2d1e40a8aafc494aa4b52db10155daca4e7c2c)

</details>
