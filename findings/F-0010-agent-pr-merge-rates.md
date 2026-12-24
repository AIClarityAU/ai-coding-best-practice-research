<details><summary>Metadata</summary>

```yaml
id: F-0010
title: "Agent-authored pull requests merge at different rates by agent and by task type"
takeaway: "Three mining studies of agent pull requests on GitHub found merge rates differ widely by agent and task: documentation and CI changes merge most, performance and bug fixes least, and each failed CI check lowers the odds."
topic: tools
status: current
verdict: test
evidence_level: E2
direction: positive
practical_value: 3
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0021, S-0022, S-0023]
independent_sources: 3
vendor_only: false
replicated: false
controlled: false
public_harness: false
disclosed_methodology: true
tool_vendors: [OpenAI, GitHub, Anthropic, Cognition, Cursor]
supersedes: []
superseded_by: []
retired_reason:
vocabulary_version: 2
decision_points: [review-process, ci-setup]
applies_when: "A team is choosing which kinds of tickets to hand to an autonomous coding agent first."
not_when: "Agent pull requests are already reviewed and merged under the same rules as human ones with tracked outcomes."
prerequisites: [CI that runs on agent pull requests]
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# Agent-authored pull requests merge at different rates by agent and by task type

**Verdict: test.** Three mining studies of agent pull requests on GitHub found merge rates differ widely by agent and task: documentation and CI changes merge most, performance and bug fixes least, and each failed CI check lowers the odds. [S-0021, S-0022, S-0023]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| Docs PRs merged 84%, performance PRs 55% [S-0023] | Other task types, same agents | Agent PRs in repositories with 100+ stars [S-0023] | E2 |
| Merge odds about 15% lower per failed CI check [S-0023] | PRs with fewer failed checks | Same sample [S-0023] | E2 |

<details><summary>Claims and proof</summary>

- Across task types, the average acceptance rate in AIDev-pop was 0.45 for Copilot, 0.67 for Cursor and 0.66 for Claude Code, with Copilot the lowest of the five agents compared [S-0022]. Quote (Section 3.1, text after Table 2): "In contrast, Copilot records the lowest overall acceptance rate (0.45) and lower acceptance across most task types. Cursor and Claude show moderate average acceptance rates of 0.67 and 0.66, respectively."
- Across five agents, merge rates by task type were highest for documentation (84%), CI (79%) and build (74%) and lowest for performance (55%) and bug-fix (64%) pull requests [S-0023]. Quote (Section 3 (RQ1), merge outcomes by task type): "Across agents, tasks with consistently higher merge rates include documentations (84%), CI (79%), and build (74%). In contrast, performance (55%) and fix (64%) display the lowest merge rates overall."
- In a logistic regression on agent-authored pull requests, each additional failed CI check was associated with about 15% lower odds of the pull request being merged [S-0023]. Quote (Section 3 (RQ1), logistic regression paragraph): "Notably, each additional failed CI check decreases the odds of a merge by about 15%."
- In AIDev-pop, 58.2% of agent-authored PRs received no explicit review, against 75.3% of human-authored PRs from the same popular repositories [S-0021]. Quote (Section 4.2, Finding #6): "Figure 6 shows that both Human-PRs and Agentic-PRs receive no explicit review in the majority of cases (75.3% and 58.2%, respectively)"

</details>

<details><summary>Method, limits and confounders</summary>

All three studies mine the public AIDev dataset; two use repositories with at least 100 stars and one uses at least 500, so per-agent rates differ between papers. Merge rate is not quality: a merged PR can still be wrong, and an unmerged one can be abandoned for reasons unrelated to the code. Agents differ in the tasks and repositories they are pointed at, so per-agent rates are not a controlled comparison of tools. Agent PRs were identified by bot names and branch patterns.

</details>

<details><summary>Small A/B test</summary>

For one month, route half of new documentation, CI and build tickets to an agent and keep the rest human. Compare merge rate, review time and reverts by task type, then decide which task types to widen.

</details>

<details><summary>Sources</summary>

- S-0021: [The Rise of AI Teammates in Software Engineering (SE) 3.0: How Autonomous Coding Agents Are Reshaping Software Engineering](https://arxiv.org/html/2507.15003v1) (Queen's University, Kingston; preprint; v1, published 2025-07-20, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20260820002613/https://arxiv.org/html/2507.15003v1); sha256:1e1194b00813f9a80fe6aa5d0119a235915029d70f8b24701a80a9d7c84ccb92)
- S-0022: [A Task-Level Evaluation of AI Agents in Open-Source Projects](https://arxiv.org/html/2602.02345v1) (Idaho State University; preprint; v1, published 2026-02-02, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20260901154427/https://arxiv.org/html/2602.02345v1); sha256:0437cf69a088c52e3de1c684acd4048e397f6a700a4d04c2ce34271fe868d5c6)
- S-0023: [Where Do AI Coding Agents Fail? An Empirical Study of Failed Agentic Pull Requests in GitHub](https://arxiv.org/html/2601.15195v1) (Drexel University; Missouri University of Science and Technology; preprint; v1, published 2026-01-21, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261205085857/https://arxiv.org/html/2601.15195v1); sha256:5d5af410f68be8715dfc541b241daa06fc168b59490835e91d3b851117552194)

</details>
