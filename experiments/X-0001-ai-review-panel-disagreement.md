<details><summary>Metadata</summary>

```yaml
id: X-0001
finding: F-0008
run_by: maintainers
status: completed
started: 2026-10-03
expected_completion: 2026-10-17
success_criteria: "Descriptive measurement, no hypothesis: how often the reviewers on a multi-reviewer AI review panel disagreed, and how often a single reviewer was the only one to block."
result: "Across 301 panel runs, the reviewers disagreed in 13.0% of runs; of 43 runs that did not pass, one reviewer alone blocked in 72.1%. No single reviewer caught every non-passing run."
```

</details>

# X-0001: how often do reviewers on an AI review panel disagree?

This is the maintainers' own measurement, run on a private repository. It is descriptive: it was not pre-registered, it has no control arm, and it does not show that a panel beats a single reviewer. It adds context to [F-0008](../findings/F-0008-ai-code-review-coverage.md) (AI code review catches a minority of known defects).

## Setup

A private software repository ran a panel of three or four AI reviewers on every pull request. Each reviewer was a separate model call with a different review brief and returned a verdict of pass or changes. Reviewer A was a general reviewer, Reviewer B focused on design, Reviewer C was an adversarial reviewer and Reviewer D focused on security. Reviewer D ran only when executable code or automation changed. The panel's overall label was not-pass when any reviewer asked for changes. All reviewers saw the same diff.

The sample is the 200 most recent pull requests that had at least one panel comment, with run comments dated 2026-10-03 to 2026-10-17. There were 331 panel comments. Of these, 29 were carried forward with no reviewer running and 1 could not be parsed, both excluded. That leaves 301 analysed runs. A pull request can have several runs, because a run follows each push that fixes earlier findings, so run-level rates mix first reviews with re-reviews.

Terms:

- Disagreement: a run with two or more reviewers where the verdicts were not all equal.
- Sole blocker: a not-pass run where exactly one reviewer asked for changes.
- One-reviewer miss for a reviewer: the share of not-pass runs, among those in which that reviewer ran, where it returned pass.

## Result, all runs

| Measure | Value |
|---|---|
| Analysed runs | 301 |
| Runs with disagreement | 39 of 301 (13.0%) |
| Not-pass runs | 43 |
| Not-pass runs with a sole blocker | 31 of 43 (72.1%) |
| Sole blocker: Reviewer A, B, C | 12, 13, 6 |
| Miss rate, Reviewer A | 21 of 43 (48.8%) |
| Miss rate, Reviewer B | 22 of 43 (51.2%) |
| Miss rate, Reviewer C | 29 of 43 (67.4%) |
| Miss rate, Reviewer D | 10 of 13 (76.9%) |

## Result by kind of change

| Kind of change | Runs | Disagreement | Not-pass runs | Sole blocker among not-pass |
|---|---|---|---|---|
| Specification documents | 210 | 25 (11.9%) | 25 | 21 of 25 (84.0%) |
| Automation and CI | 57 | 12 (21.1%) | 12 | 8 of 12 (66.7%) |
| Application code | 24 | 1 (4.2%) | 1 | 1 of 1 |
| Documentation | 10 | 1 (10.0%) | 5 | 1 of 5 (20.0%) |

## Limits

- Small counts: the not-pass runs are 43 in total and 1 to 25 per kind of change, so the per-kind percentages are unstable.
- Reviewer D ran on a different and smaller set of runs, so its miss rate is not comparable with the others.
- The reviewers saw the same diff and may be correlated. Verdicts were only pass or changes.
- Kind of change was taken from each pull request's final file list, and a pull request can change files between pushes.
- A not-pass run in which one reviewer alone asked for changes shows that the others missed something that reviewer found. It does not show that the reviewer was right.
- One organisation, one panel design, one period of two weeks.
