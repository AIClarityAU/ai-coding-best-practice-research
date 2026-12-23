<details><summary>Metadata</summary>

```yaml
id: F-0012
title: "AI adoption raises review load: larger pull requests, longer reviews and more issues per PR"
takeaway: "Engineering telemetry found high-AI-adoption teams merged more pull requests but review time rose 91% and PR size 154%; a vendor-run review analysis counted more issues in AI-authored PRs."
topic: review
status: current
verdict: test
evidence_level: E2
direction: negative
practical_value: 4
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0027, S-0028]
independent_sources: 1
vendor_only: false
replicated: false
controlled: false
public_harness: false
disclosed_methodology: true
tool_vendors: [CodeRabbit]
supersedes: []
superseded_by: []
retired_reason:
vocabulary_version: 2
decision_points: [review-process]
applies_when: "A team is rolling out AI coding tools and review is done by a fixed number of people."
not_when: "Review capacity has already been measured and scaled with AI-assisted output."
prerequisites: [PR size and review-time metrics]
effort: medium
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
> **Includes vendor-run evidence** (S-0028 by CodeRabbit): produced by the vendor of the tool assessed, and not counted as an independent source.
<!-- END GENERATED BANNERS -->
# AI adoption raises review load: larger pull requests, longer reviews and more issues per PR

**Verdict: test.** Engineering telemetry found high-AI-adoption teams merged more pull requests but review time rose 91% and PR size 154%; a vendor-run review analysis counted more issues in AI-authored PRs. [S-0027, S-0028]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| PR review time up 91% [S-0027] | Same teams at their lowest-adoption quarters | Over 10,000 developers per the report [S-0027] | E2 |
| 10.83 issues per AI-authored PR [S-0028] | 6.45 for human-only PRs [S-0028] | 470 PRs [S-0028] | E2 |

<details><summary>Claims and proof</summary>

- The vendor reports that developers on teams with high AI adoption completed 21% more tasks and merged 98% more pull requests, while PR review time increased 91% [S-0027]. Quote (Key finding #1): "Developers on teams with high AI adoption complete 21% more tasks and merge 98% more pull requests, but PR review time increases 91%, revealing a critical bottleneck: human approval."
- The vendor reports that AI adoption was consistently associated with a 9% increase in bugs per developer and a 154% increase in average PR size [S-0027]. Quote (Key finding #3): "AI adoption is consistently associated with a 9% increase in bugs per developer and a 154% increase in average PR size."
- The vendor reports no significant correlation between AI adoption and improvements in throughput, DORA metrics or quality KPIs at the company level [S-0027]. Quote (Key finding #4): "Despite these team-level changes, we observed no significant correlation between AI adoption and improvements at the company level."
- The vendor reports that across 470 pull requests, AI-authored changes produced 10.83 issues per PR against 6.45 for human-only PRs [S-0028]. Quote (Top 10 findings, item 1): "Across 470 PRs, AI-authored changes produced 10.83 issues per PR, compared to 6.45 for human-only PRs."
- The vendor reports that logic and correctness issues were 75% more common in AI-authored pull requests than in human-only ones [S-0028]. Quote (Top 10 findings, item 3): "Logic and correctness issues were 75% more common in AI PRs."

</details>

<details><summary>Method, limits and confounders</summary>

The Faros figures are correlational telemetry from the vendor's own customers, comparing each team's low- and high-adoption quarters; Faros sells engineering analytics, not the AI tools assessed. The CodeRabbit figures were produced with the vendor's own AI review tool, and the vendor sells AI review, so that source is labelled vendor-run; it inferred AI authorship from co-author signals and says it cannot guarantee the labels. Neither source gives confidence intervals on these pages.

</details>

<details><summary>Small A/B test</summary>

Track median PR size and time to first review for two months before and after enabling AI tools on one team, against a team that has not enabled them. Cap PR size if review time rises faster than merged output.

</details>

<details><summary>Sources</summary>

- S-0027: [The AI Productivity Paradox Report 2025](https://www.faros.ai/blog/ai-productivity-paradox-report-2025) (Faros AI; vendor-report; published 2025-07-23, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261223041439/https://www.faros.ai/blog/ai-software-engineering); sha256:5a592416d5cfab2dfd764eab2ef7ef8790db5d49eae37037e4ca0e45bb64c917)
- S-0028: [Our new report: AI code creates 1.7x more problems](https://www.coderabbit.ai/blog/state-of-ai-vs-human-code-generation-report) (CodeRabbit; vendor-report; **vendor-run** published 2025-12-17, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261209171922/https://www.coderabbit.ai/blog/state-of-ai-vs-human-code-generation-report); sha256:4acfd1ec3c42a96f1952aedbf276133e7aabef025bb5e057fe129acdb3aa3917)

</details>
