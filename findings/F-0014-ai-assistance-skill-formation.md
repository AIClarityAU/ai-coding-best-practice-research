<details><summary>Metadata</summary>

```yaml
id: F-0014
title: "AI assistance while learning a new library lowered later quiz scores without saving significant time"
takeaway: "In a randomised trial with 52 developers learning an unfamiliar library, the AI-assisted group scored 17% lower on a later quiz and was not significantly faster; heavy delegation scored lowest. Vendor-run."
topic: methodology
status: current
verdict: test
evidence_level: E1
direction: negative
practical_value: 4
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0032]
independent_sources: 0
vendor_only: true
replicated: false
controlled: true
public_harness: false
disclosed_methodology: true
tool_vendors: [Anthropic]
supersedes: []
superseded_by: []
retired_reason:
vocabulary_version: 2
decision_points: [project-start, test-strategy]
applies_when: "Developers are learning a new library, language or codebase with an AI assistant available."
not_when: "The developer already knows the technology and the goal is output, not learning."
prerequisites: []
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
> **Vendor-run evidence only** (S-0032 by Anthropic). Every source was produced by the vendor of the tool assessed. No independent source confirms it, so it cannot rank above E1.
<!-- END GENERATED BANNERS -->
# AI assistance while learning a new library lowered later quiz scores without saving significant time

**Verdict: test.** In a randomised trial with 52 developers learning an unfamiliar library, the AI-assisted group scored 17% lower on a later quiz and was not significantly faster; heavy delegation scored lowest. Vendor-run. [S-0032]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| Quiz score 4.15 points lower on a 27-point quiz [S-0032] | Control group without AI | 52 participants, 26 per arm [S-0032] | E1 |

<details><summary>Claims and proof</summary>

- In a randomised experiment where developers learned an unfamiliar asynchronous Python library, the AI-assistance group scored 4.15 points lower on a 27-point quiz, which the authors describe as a 17% score difference or 2 grade points. [S-0032]. Quote (Section 5.2.2, Results): "There is a 4.15 point difference between the means of the treatment and control groups. For a 27-point quiz, this translates into a 17% score difference or 2 grade points."
- The authors report the quiz-score reduction was statistically significant (Cohen d=0.738, p=0.01) while AI use did not significantly improve task completion time. [S-0032]. Quote (Section 5.2.2, Results): "while using AI to complete our coding task did not significantly improve task completion time, the level of skill formation gained by completing the task, measured by our quiz, is significantly reduced (Cohen d=0.738, p=0.01)."
- The main study had 52 participants, 26 in each of the control and treatment groups. [S-0032]. Quote (Section 5.2.1, Participants): "In our main study, 52 participants completed the task, 26 for each of the control and treatment groups."
- Low-scoring interaction patterns generally involved heavy reliance on AI for code generation or debugging, with average quiz scores below 40% [S-0032]. Quote (Section 6.1, AI Interaction patterns): "Low-scoring patterns generally involved a heavy reliance on AI, either through code generation or debugging. The average quiz scores in these groups are less than 40%."
- Interaction patterns where participants used AI for code generation, conceptual queries or both, while staying cognitively engaged, had average quiz scores of 65% or higher. [S-0032]. Quote (Section 6.1, AI Interaction patterns): "High-scoring interaction patterns were clusters of behaviors where the average quiz score is 65% or higher. Participants in these clusters used AI both for code generation, conceptual queries or a combination of the two."

</details>

<details><summary>Method, limits and confounders</summary>

The trial is randomised and pre-registered, but its authors work for a maker of AI coding assistants, so it is labelled vendor-run and capped at E1; the result runs against the vendor's commercial interest. The sample is small, the task short and limited to one Python library, and the quiz excludes code writing. The interaction-pattern groups are post-hoc clusters.

</details>

<details><summary>Small A/B test</summary>

For onboarding tasks, alternate new starters between using the assistant for explanations only and using it freely. Quiz both groups on the codebase after two weeks.

</details>

<details><summary>Sources</summary>

- S-0032: [How AI Impacts Skill Formation](https://arxiv.org/html/2601.20245v1) (Anthropic; preprint; **vendor-run** v1, published 2026-01-28, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261220054132/https://arxiv.org/html/2601.20245v1); sha256:24e4fe11006c70c4be9b0b60058fb010f0280755e98d55a48dc3260dfba5b34e)

</details>
