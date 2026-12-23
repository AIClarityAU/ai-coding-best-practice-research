<details><summary>Metadata</summary>

```yaml
id: F-0025
title: "Feature-driven development with agents: no comparative study; one FDD-inspired design beat baselines on 15 apps"
takeaway: "No study compares feature-driven development with spec-driven or other methods for agents. One framework simulating the FDD workflow built more complete Android apps than the tools it compared, in its authors' own 15-app test."
topic: methodology
status: current
verdict: watch
evidence_level: E2
direction: positive
practical_value: 2
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-06-23
sources: [S-0057]
independent_sources: 1
vendor_only: false
replicated: false
controlled: false
public_harness: false
disclosed_methodology: true
tool_vendors: [Anthropic]
supersedes: []
superseded_by: []
retired_reason:
vocabulary_version: 2
decision_points: [project-start]
applies_when: "A team is considering organising agent work feature by feature on a greenfield app."
not_when: "The team wants a method ranked by comparative evidence; none exists yet."
prerequisites: []
effort: medium
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# Feature-driven development with agents: no comparative study; one FDD-inspired design beat baselines on 15 apps

**Verdict: watch.** No study compares feature-driven development with spec-driven or other methods for agents. One framework simulating the FDD workflow built more complete Android apps than the tools it compared, in its authors' own 15-app test. [S-0057]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| Function Completeness 3.56, build success 100% [S-0057] | Claude Code 2.27 and 73.3% [S-0057] | 15 Android apps, 4 raters [S-0057] | E2 |

<details><summary>Claims and proof</summary>

- The EvoDev authors describe their framework as a multi-agent design that simulates the feature-driven development (FDD) workflow, inspired by the classic FDD methodology [S-0057]. Quote (Section 2.2, end): "Therefore, inspired by the strengths and adaptation, we design a multi-agent framework to simulate the FDD workflow."
- Claude Code reached a 73.3% build success rate and a Function Completeness of 2.27, which the authors call low [S-0057]. Quote (Section 5.1, RQ1 results): "Claude Code achieves a high build success rate of 73.3%. However, its Function Completeness remains low at 2.27."
- EvoDev reached a 100% build success rate and the highest Function Completeness of 3.56 among the compared tools [S-0057]. Quote (Section 5.1, RQ1 results, Table 2): "In contrast, EvoDev outperforms all baselines in both functional and non-functional metrics. It achieves a perfect build success rate of 100% and the highest Function Completeness of 3.56."
- After assessing the manual evaluation effort, the authors fixed the evaluation dataset at 15 Android applications [S-0057]. Quote (Section 4.3.1, Dataset): "After assessing the manual efforts required for evaluation, we first fixed the size of the dataset to 15 Android applications."
- Four participants individually performed a manual evaluation of all generated applications [S-0057]. Quote (Section 4.3.4, Manual Evaluation): "We then invited four participants to individually perform a manual evaluation of all applications in sequence, i.e., the assessment for the same applications should be completed before proceeding to the next."

</details>

<details><summary>Method, limits and confounders</summary>

The authors evaluate their own framework on a small benchmark they built, with manual ratings on a four-point scale. It simulates an FDD workflow with agents; it does not test FDD as practised by human teams, and it does not compare FDD with spec-driven development. Android only.

</details>

<details><summary>Small A/B test</summary>

Not yet worth a team experiment on this evidence. If you try feature-by-feature agent work, compare it with your current workflow on build success and rework for a handful of features.

</details>

<details><summary>Sources</summary>

- S-0057: [EvoDev: An Iterative Feature-Driven Framework for End-to-End Software Development with LLM-based Agents](https://arxiv.org/html/2511.02399v1) (Fudan University; Nanyang Technological University; preprint; v1, published 2025-11-04, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20251105031359/https://arxiv.org/html/2511.02399v1); sha256:127c60a9647c3615e4ecd029d7f4f7e90b7e31dd59205bc0aedcd6ece971950e)

</details>
