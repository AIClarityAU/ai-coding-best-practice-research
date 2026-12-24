<details><summary>Metadata</summary>

```yaml
id: F-0013
title: "Randomised trials inside companies found throughput gains from AI code assistants, mostly for junior developers"
takeaway: "Pooled field experiments at three companies found 26% more completed tasks with an AI assistant, larger for less experienced developers; a Google trial estimated 21% less time but not significant. Both are vendor-run."
topic: evals
status: current
verdict: test
evidence_level: E1
direction: positive
practical_value: 4
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0030, S-0031]
independent_sources: 0
vendor_only: true
replicated: false
controlled: true
public_harness: false
disclosed_methodology: true
tool_vendors: [Microsoft, GitHub, Google]
supersedes: []
superseded_by: []
retired_reason:
vocabulary_version: 2
decision_points: [project-start]
applies_when: "A team wants an expected size of effect before rolling out an AI code assistant, especially with many junior developers."
not_when: "The work is agentic multi-file changes on a mature codebase the developers know well; see F-0001."
prerequisites: [a way to count completed tasks per developer]
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
> **Vendor-run evidence only** (S-0030 by Microsoft Research page (co-authors include Microsoft staff); S-0031 by Google). Every source was produced by the vendor of the tool assessed. No independent source confirms it, so it cannot rank above E1.
<!-- END GENERATED BANNERS -->
# Randomised trials inside companies found throughput gains from AI code assistants, mostly for junior developers

**Verdict: test.** Pooled field experiments at three companies found 26% more completed tasks with an AI assistant, larger for less experienced developers; a Google trial estimated 21% less time but not significant. Both are vendor-run. [S-0030, S-0031]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| Completed tasks up 26.08% (SE 10.3%) [S-0030] | Developers not given the tool | 4,867 developers, three companies [S-0030] | E1 |
| About 21% less time on task, not significant at 0.05 [S-0031] | No-AI arm | Google engineers, one task [S-0031] | E1 |

<details><summary>Claims and proof</summary>

- Pooling three field experiments at Microsoft, Accenture and an anonymous large company, developers given an AI coding assistant completed 26.08% more tasks (standard error 10.3%) across 4,867 developers, with less experienced developers showing higher adoption and larger gains. [S-0030]. Quote (Abstract): "when data is combined across three experiments and 4,867 developers, our analysis reveals a 26.08% increase (SE: 10.3%) in completed tasks among developers using the AI tool. Notably, less experienced developers had higher adoption rates and greater productivity gains."
- The Google trial reports a best estimate of about 21% less time on task with AI after controlling for known factors, with a large confidence interval. [S-0031]. Quote (Abstract): "Our best estimate of the size of this effect, controlling for factors known to influence developer time on task, stands at about 21%, although our confidence interval is large."
- The same paper states the adjusted estimate is not statistically significant at the 0.05 level. [S-0031]. Quote (Section VI-B, regression paragraph): "However, our confidence intervals are large, and as a result the estimate is not statistically significant at the p<0.05p<0.05 level"

</details>

<details><summary>Method, limits and confounders</summary>

Both are randomised, which would earn E4, but each was run or co-authored by the company that makes the tool tested, so the ladder caps them at E1 (vendor-run). The tools were code-completion assistants of 2023 and 2024, not autonomous agents. The pooled field result is an instrumental-variable estimate; the Google abstract calls its effect significant while its own regression section reports the adjusted estimate is not significant at the 0.05 level. Read together with the independent METR trial in F-0001, which found a slowdown for experienced developers on familiar repositories.

</details>

<details><summary>Small A/B test</summary>

Randomise access by developer for six weeks, stratified by seniority. Compare completed tickets and escaped defects per developer, and report juniors and seniors separately.

</details>

<details><summary>Sources</summary>

- S-0030: [The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers](https://www.microsoft.com/en-us/research/?p=1148213) (Microsoft Research page (co-authors include Microsoft staff); paper; **vendor-run** published 2025-06, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261223040557/https://www.microsoft.com/en-us/research/publication/the-effects-of-generative-ai-on-high-skilled-work-evidence-from-three-field-experiments-with-software-developers/); sha256:da2c30ecafcbd1b09d45e9c26f22e57e4fc45d14ba366ceda95dd3a6cacb1efd)
- S-0031: [How much does AI impact development speed? An enterprise-based randomized controlled trial](https://arxiv.org/html/2410.12944v2) (Google; preprint; **vendor-run** v2, published 2024-10, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261109132102/https://arxiv.org/html/2410.12944v2); sha256:078f71caf9bbe07d162491683e6511e6301606764abe94be12762ee63e9a7a82)

</details>
