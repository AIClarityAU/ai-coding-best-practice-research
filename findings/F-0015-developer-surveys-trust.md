<details><summary>Metadata</summary>

```yaml
id: F-0015
title: "Developers use AI tools widely but many distrust their accuracy"
takeaway: "Large 2025 surveys report near-universal AI use alongside low trust: more developers distrust AI accuracy than trust it, and almost-right answers are the top frustration. Self-reported."
topic: evals
status: current
verdict: watch
evidence_level: E2
direction: negative
practical_value: 2
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0033, S-0034, S-0035]
independent_sources: 2
vendor_only: false
replicated: false
controlled: false
public_harness: false
disclosed_methodology: true
tool_vendors: [Google]
supersedes: []
superseded_by: []
retired_reason:
vocabulary_version: 2
decision_points: [review-process]
applies_when: "A team is planning time for verifying AI output, or setting expectations for an AI rollout."
not_when: "The team has its own measured data on AI output quality."
prerequisites: []
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
> **Includes vendor-run evidence** (S-0033 by Google Cloud DORA): produced by the vendor of the tool assessed, and not counted as an independent source.
<!-- END GENERATED BANNERS -->
# Developers use AI tools widely but many distrust their accuracy

**Verdict: watch.** Large 2025 surveys report near-universal AI use alongside low trust: more developers distrust AI accuracy than trust it, and almost-right answers are the top frustration. Self-reported. [S-0033, S-0034, S-0035]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| 46% distrust AI accuracy [S-0034] | 33% trust it [S-0034] | Self-selected survey respondents [S-0034] | E2 |

<details><summary>Claims and proof</summary>

- Google Cloud's 2025 DORA report states that AI adoption among software development professionals has reached 90%, a 14% increase from the previous year. [S-0033]. Quote (Section: Massive adoption meets major productivity gains): "This year's report reveals a significant finding: AI adoption among software development professionals has surged to 90%, marking a 14% increase from last year."
- The same DORA summary reports that 24% of respondents have a great deal (4%) or a lot (20%) of trust in AI, while 30% trust it a little (23%) or not at all (7%). [S-0033]. Quote (Section: A trust and productivity paradox): "While 24% of respondents report a "great deal" (4%) or "a lot" (20%) of trust in AI, 30% trust it "a little" (23%) or "not at all" (7%)."
- In Stack Overflow's developer survey, more developers actively distrust the accuracy of AI tools (46%) than trust it (33%) [S-0034]. Quote (Section 3.2, Accuracy of AI tools): "More developers actively distrust the accuracy of AI tools (46%) than trust it (33%)"
- In the same survey, 66% of developers cite AI solutions that are almost right but not quite as their biggest single frustration, and 45% cite debugging AI-generated code being more time-consuming. [S-0034]. Quote (Section 3.2, AI tool frustrations): "The biggest single frustration, cited by 66% of developers, is dealing with "AI solutions that are almost right, but not quite," which often leads to the second-biggest frustration: "Debugging AI-generated code is more time-consuming" (45%)"
- In a longitudinal study of engineers surveyed twice, the negative developer-experience cohort nearly doubled from 14% to 27% [S-0035]. Quote (Developer experience cohort analysis (Figure 7 discussion)): "The Negative cohort nearly doubled from 14% to 27%, while the Positive cohort showed poor retention at 37%."

</details>

<details><summary>Method, limits and confounders</summary>

All three are self-reported perceptions, not measured outcomes. The Stack Overflow survey is self-selected. The DORA summary is published by Google, which sells AI developer tools, so it is labelled vendor-run; the full report is a PDF not checked here. The Auckland panel lost about two fifths of its respondents between waves.

</details>

<details><summary>Small A/B test</summary>

Not applicable: this is context for planning verification time, not a technique to test.

</details>

<details><summary>Sources</summary>

- S-0033: [How are developers using AI? Inside our 2025 DORA report](https://blog.google/innovation-and-ai/technology/developers-tools/dora-report-2025/) (Google Cloud DORA; survey; **vendor-run** published 2025-09-23, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261122005858/https://blog.google/innovation-and-ai/technology/developers-tools/dora-report-2025/); sha256:e49924a3430e8cdbfc64028691b30aed8f1a7500ed1359d7b8950b04b843f41f)
- S-0034: [Stack Overflow Developer Survey 2025: AI](https://survey.stackoverflow.co/2025/ai) (Stack Overflow; survey; published 2025, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261220213701/https://survey.stackoverflow.co/2025/ai); sha256:7ff40223c13ea02b90d091fe2bf634fdc3765017abac99a0b9f6650b36a9036f)
- S-0035: [The Impact of AI Coding Assistants on Software Engineering: A Longitudinal Study](https://arxiv.org/html/2605.23135) (University of Auckland; preprint; v2, published 2026-05, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261223040629/https://arxiv.org/html/2605.23135); sha256:07c9edc08de3dd9f41d9317113ffe0b3082f42a08141c5cd870adcc3c5fc289f)

</details>
