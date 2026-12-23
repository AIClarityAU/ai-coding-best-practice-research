<details><summary>Metadata</summary>

```yaml
id: F-0017
title: "AI code review comments are acted on far less often than human review comments"
takeaway: "Three mining studies found AI review suggestions are adopted or acted on much less often than human ones, and agent pull requests reviewed only by bots merge less often than human-reviewed ones."
topic: review
status: current
verdict: test
evidence_level: E2
direction: negative
practical_value: 4
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0038, S-0039, S-0040]
independent_sources: 3
vendor_only: false
replicated: false
controlled: false
public_harness: false
disclosed_methodology: true
tool_vendors: [GitHub, CodeRabbit]
supersedes: []
superseded_by: []
retired_reason:
vocabulary_version: 2
decision_points: [review-process]
applies_when: "A team uses or plans an AI review bot on pull requests."
not_when: "The team already tracks which bot comments lead to code changes and has tuned the bot."
prerequisites: [a way to see which review comments led to changes]
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# AI code review comments are acted on far less often than human review comments

**Verdict: test.** Three mining studies found AI review suggestions are adopted or acted on much less often than human ones, and agent pull requests reviewed only by bots merge less often than human-reviewed ones. [S-0038, S-0039, S-0040]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| 16.6% of agent review suggestions adopted [S-0038] | 56.5% of human suggestions [S-0038] | Inline review conversations in 300 projects [S-0038] | E2 |
| Bot-only reviewed agent PRs merged 45.20% [S-0040] | Human-only reviewed 68.37% [S-0040] | Agent PRs from the AIDev dataset [S-0040] | E2 |

<details><summary>Claims and proof</summary>

- In review conversations on open-source GitHub projects, AI agents made 88,011 code suggestions versus 25,673 from human reviewers, but 16.6% of agent suggestions were adopted versus 56.5% of human suggestions. [S-0038]. Quote (Section I, RQ3 summary): "although AI agents generate more code suggestions (88,011 vs. 25,673), human reviewers achieve significantly higher adoption rates (56.5% vs. 16.6%)."
- Review conversations where an AI agent had the last response were rejected at 15.6% on average, versus 7.8% where a human had the last response. [S-0038]. Quote (Section III-B, RQ2 findings): "conversations where an AI agent has the last response are rejected at 15.6%, while those where a human contributor has the last response are rejected at only 7.8%."
- Across popular AI code-review GitHub Actions, 60% of valid human review comments led to code changes, compared with 0.9% to 19.2% of valid AI-generated comments depending on the tool. [S-0039]. Quote (Section V, Discussion): "In general, human-authored review comments are much more likely to be addressed than AI-generated ones: 60% of valid human review comments led to code changes, compared to only 0.9%–19.2% for valid AI-generated comments depending on the tool (Table IX)."
- In a sample of agent-authored pull requests, those reviewed only by code review agents had a 45.20% merge rate, 23.17 percentage points lower than human-only reviewed pull requests (68.37%). [S-0040]. Quote (Abstract): "CRA-only PRs achieve a 45.20% merge rate, 23.17 percentage points lower than human-only PRs (68.37%), with significantly higher abandonment."
- Among closed pull requests reviewed only by code review agents, 60.2% fell into the 0-30% signal range, and 12 of 13 agents had average signal ratios below 60%. [S-0040]. Quote (Abstract): "Our signal-to-noise analysis reveals that 60.2% of closed CRA-only PRs fall into the 0–30% signal range, and 12 of 13 CRAs exhibit average signal ratios below 60%, indicating substantial noise in automated review feedback."

</details>

<details><summary>Method, limits and confounders</summary>

All three are observational studies of open-source repositories. Adoption is inferred from later edits to the commented lines, which can miss or over-count. Bot-only review may be used on weaker PRs to begin with, so the merge gap is not caused by the bot alone. Read with F-0008, where AI review tools detected a minority of known defects.

</details>

<details><summary>Small A/B test</summary>

For a month, record for every bot comment whether it led to a change and whether a human would have raised it. Turn off the comment categories with the lowest acted-on rate and compare review time.

</details>

<details><summary>Sources</summary>

- S-0038: [Human-AI Synergy in Agentic Code Review](https://arxiv.org/html/2603.15911v1) (Queen's University, Kingston; preprint; v1, published 2026-03-16, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261001062401/https://arxiv.org/html/2603.15911v1); sha256:2a678689360f898a27615255a48a37668dd6fde9240c20c4b7d64ac53b1498ca)
- S-0039: [Does AI Code Review Lead to Code Changes? A Case Study of GitHub Actions](https://arxiv.org/html/2508.18771v2) (Nanjing University; preprint; v2, published 2025-08, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20260731172844/https://arxiv.org/html/2508.18771v2); sha256:79306b08b47117605158b23fdf6dfac3cda3bff54680c05b12c87fe0b08fd5ec)
- S-0040: [From Industry Claims to Empirical Reality: An Empirical Study of Code Review Agents in Pull Requests](https://arxiv.org/html/2604.03196v1) (Kennesaw State University; preprint; v1, published 2026-04-03, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261124193217/https://arxiv.org/html/2604.03196v1); sha256:48f5ed6abe4c9a097b39a110990c2d8558dbfb734f903e0bad4e9a343952f03b)

</details>
