<details><summary>Metadata</summary>

```yaml
id: F-0011
title: "After merge, agent code is not uniformly worse than human code; outcomes vary by agent and by review"
takeaway: "Post-merge studies of agent pull requests found revert rates and later modification vary by agent, some agents doing better than humans, while projects that skip review on agent code carry more maintenance."
topic: tools
status: current
verdict: watch
evidence_level: E2
direction: "null"
practical_value: 3
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0024, S-0025, S-0026]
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
decision_points: [review-process]
applies_when: "A team is deciding whether agent pull requests may be merged with lighter review than human ones."
not_when: "All agent code already gets the same review as human code."
prerequisites: []
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# After merge, agent code is not uniformly worse than human code; outcomes vary by agent and by review

**Verdict: watch.** Post-merge studies of agent pull requests found revert rates and later modification vary by agent, some agents doing better than humans, while projects that skip review on agent code carry more maintenance. [S-0024, S-0025, S-0026]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| Codex PRs reverted 6.1%, Devin 14.5% [S-0024] | Human PRs 11.5% [S-0024] | Five agents, matched human baseline [S-0024] | E2 |
| About 6% more maintenance burden per 10-point rise in no-review rate [S-0026] | Projects that review more agent code | Repositories with sustained agent contributions [S-0026] | E2 |

<details><summary>Claims and proof</summary>

- In an observational comparison of agent and human pull requests, Codex-authored PRs were reverted at 6.1% against 11.5% for human PRs (odds ratio 0.50), while Devin PRs were reverted at 14.5% (odds ratio 1.31) [S-0024]. Quote (Abstract): "Codex-authored PRs were reverted about half as often as human PRs (6.1% vs. 11.5%, odds ratio 0.50), while Devin PRs were reverted more often (14.5%, odds ratio 1.31)."
- Agent code pooled across five vendors was less likely than human code to contain a security smell (odds ratio 0.63), driven by fewer hardcoded credentials and eval-style constructs [S-0024]. Quote (Abstract): "Second, agent code pooled across vendors was less likely than human code to contain a security smell (odds ratio 0.63), driven by fewer hardcoded credentials and eval-style constructs."
- In a survival analysis within the same repositories, agent-attributed lines were modified later than human lines when each PR was weighted equally (HR = 0.83, 95% CI 0.75 to 0.93), a difference attributed mainly to Copilot and Codex (HR = 0.76) [S-0025]. Quote (Abstract): "Agent-attributed code is not modified sooner than human code. When each PR is weighted equally, agent-attributed lines are modified later (HR = 0.83, 95% CI [0.75, 0.93]). This difference comes from the supervised assistants, mainly Copilot and Codex (HR = 0.76)."
- Across agentic contributions, each 10 percentage-point increase in a project's no-review rate was associated with roughly a 6% increase in agentic maintenance burden on average [S-0026]. Quote (Abstract): "In particular, each 10 percentage-point increase in a project's no-review rate is associated with roughly a 6% increase in agentic maintenance burden on average."

</details>

<details><summary>Method, limits and confounders</summary>

All three are observational and read from abstract pages only; per-agent differences may reflect task mix and repositories rather than the tool. One survival result is significant only when each PR is weighted equally. The security-smell finding points the other way from the post-merge study's statement that agent contributions introduce more security weaknesses; the two use different repositories and definitions. Compare F-0006 on security.

</details>

<details><summary>Small A/B test</summary>

For a quarter, tag every agent-authored merge. Track reverts and follow-up fixes within 30 days against human merges in the same repositories, split by whether the agent PR had a human review.

</details>

<details><summary>Sources</summary>

- S-0024: [Not All Agents Are Equal: Code Quality and Post-Merge Maintenance Across Five Autonomous Coding Agents in the Wild](https://arxiv.org/abs/2609.17598) (Single author (affiliation not shown on the page); preprint; v1, published 2026-09-12, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261208220351/https://arxiv.org/abs/2609.17598); sha256:1c01ec3545fd3df97ee1f9e9659bcf1ddf5d3b48643e41004b5a3d5192832d8b)
- S-0025: [Will It Survive? Deciphering the Fate of AI Agent-Authored Code in Open Source](https://arxiv.org/abs/2601.16809) (Authors listed on the arXiv page (not a tool vendor); preprint; v3, published 2026-01-23, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261108043717/https://arxiv.org/abs/2601.16809); sha256:58e68551e7fbcb89848d8f99f0d095149ad85c696f525a2cffa08f619291ecd9)
- S-0026: [Do These Violent Delights Have Violent Ends? Measuring the Post-Merge Fate of Agentic Code](https://arxiv.org/abs/2607.09902) (Authors listed on the arXiv page (not a tool vendor); preprint; v1, published 2026-07-10, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261128203032/https://arxiv.org/abs/2607.09902); sha256:ba579325bac81bd67aa153b821f1584a33dd6bb725b529061d7167a11c326968)

</details>
