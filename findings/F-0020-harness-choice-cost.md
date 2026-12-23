<details><summary>Metadata</summary>

```yaml
id: F-0020
title: "Harness choice moves token cost much more than success rate"
takeaway: "Paired same-model comparisons found little difference in pass rate between harnesses but large differences in cost, up to 40 times the tokens per solved task; under a tight context window one harness change raised solutions sharply."
topic: frameworks
status: current
verdict: test
evidence_level: E2
direction: "null"
practical_value: 3
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0044, S-0045, S-0046]
independent_sources: 3
vendor_only: false
replicated: false
controlled: false
public_harness: false
disclosed_methodology: true
tool_vendors: []
supersedes: []
superseded_by: []
retired_reason:
vocabulary_version: 2
decision_points: [harness-config]
applies_when: "A team is choosing between agent harnesses or CLI agents for the same model."
not_when: "Cost is not a constraint and only success rate matters."
prerequisites: [token usage logs per task]
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# Harness choice moves token cost much more than success rate

**Verdict: test.** Paired same-model comparisons found little difference in pass rate between harnesses but large differences in cost, up to 40 times the tokens per solved task; under a tight context window one harness change raised solutions sharply. [S-0044, S-0045, S-0046]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| Pass-rate gap -1.25 pp, CI -10.0 to +7.5 [S-0044] | Neutral harness, same model | 80 tasks per pairing [S-0044] | E2 |
| Up to 40x tokens per solved task [S-0045] | Other open-source harnesses, same model | 50 Terminal-Bench Pro tasks [S-0045] | E2 |

<details><summary>Claims and proof</summary>

- The paired difference between the vendor-native and a neutral harness was -1.25 pp for Opus 4.8 (48.8% vs 50.0%, bootstrap 95% CI -10.0 to +7.5) and +1.25 pp for GPT-5.5 (55.6% vs 54.4%, CI -4.4 to +6.9), so neither contrast showed an average advantage for either harness [S-0044]. Quote (Abstract): "Neither contrast resolves an average advantage for either harness: -1.25 pp for Opus 4.8 (48.8% vs 50.0%, task-bootstrap 95% CI [-10.0, +7.5]) and +1.25 pp for GPT-5.5 (55.6% vs 54.4%, CI [-4.4, +6.9])."
- The author reports that 58 runs on the Anthropic account left no usage record, and that allocating that spend to either cell would move the Opus cost ratio between 0.7 and 2.3, so the billed cost ordering is unresolved [S-0044]. Quote (Abstract): "On the Anthropic account 58 runs left no usage record, and allocating that spend to either cell would move the Opus ratio between 0.7 and 2.3, so the billed ordering is unresolved."
- In a workshop study of open-source coding-agent harnesses, harness choice produced up to a 40x difference in tokens consumed per solved task while paired pass-rate differences within a model stayed within 0-8 percentage points [S-0045]. Quote (Abstract): "harness choice produces up to a $\mathbf{40\times}$ difference in tokens consumed per solved task while paired pass-rate differences within a model remain within 0-8 percentage points (95% paired-task bootstrap CIs include zero for all but the largest pairwise gap)"
- On a 169-task SWE-bench Verified comparison with a 20,480-token window and a fixed 480-second attempt endpoint, the treatment configuration raised mean per-task fail-to-pass fraction from 28 percent to 49 percent and complete solutions from 43 to 72 [S-0046]. Quote (Abstract): "The tight-window Verified comparison uses 169 tasks, a 20,480-token window, and a fixed 480-second attempt endpoint; on this cohort, treatment raises mean per-task F2PF from 28 percent to 49 percent and complete solutions from 43 to 72."

</details>

<details><summary>Method, limits and confounders</summary>

Three small studies, two by single authors, all read from abstract pages. One uses a private task suite that cannot be audited, and its cost ratio is uncertain because some runs left no usage record. The workshop study's confidence intervals include zero for all but its largest gap. The tight-window result uses the author's own treatment under an artificial context limit. Compare F-0021 on context handling.

</details>

<details><summary>Small A/B test</summary>

Run your two candidate harnesses on the same twenty tasks with the same model. Record tokens and cost per solved task as well as pass rate, and pick on cost when pass rates are within a few points.

</details>

<details><summary>Sources</summary>

- S-0044: [Harness or Model? Isolating the Harness Effect in Agentic Coding with a Contamination-Controlled Private Suite](https://arxiv.org/abs/2609.11987) (Single author (no organisation stated); preprint; v1, published 2026-09-08, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261203092326/https://arxiv.org/abs/2609.11987); sha256:4fbb8782dfcbc60d69b09beae4042421b309de50c13807bce7e621d79c5e5b89)
- S-0045: [The Scaffold Effect in Coding Agents: Harness Choice as a Hidden Variable in Coding-Agent Evaluation](https://icml.cc/virtual/2026/82739) (Workshop authors (ICML 2026 Deep Learning for Code workshop); paper; published 2026, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261124195151/https://icml.cc/virtual/2026/82739); sha256:5328e69ef8f436239f8b9bf65eba1061af5b0e6823c8c01a8441f57be07ad2f9)
- S-0046: [Same Model, Different Harness: Different Coding-Agent Results](https://arxiv.org/abs/2608.26218) (Single author (no organisation stated); preprint; v1, published 2026-08-26, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261208064925/https://arxiv.org/abs/2608.26218); sha256:a5afc55b8833752f3f6438254e4f0f1380cdd8a1dedb085418040942a5470bfe)

</details>
