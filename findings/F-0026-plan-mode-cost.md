<details><summary>Metadata</summary>

```yaml
id: F-0026
title: "Plan mode: one benchmark found the same accuracy at about double the cost"
takeaway: "An independent benchmark of a CLI agent's plan mode on 22 open-source tasks found the same 87% accuracy as one-shot prompting at about twice the cost and more time; scoring is not described."
topic: methodology
status: current
verdict: watch
evidence_level: E2
direction: "null"
practical_value: 3
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0058]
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
decision_points: [harness-config]
applies_when: "A team uses a separate planning step or plan mode on every agent task."
not_when: "Tasks are large or ambiguous enough that a plan is reviewed and changed by a person before coding."
prerequisites: []
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# Plan mode: one benchmark found the same accuracy at about double the cost

**Verdict: watch.** An independent benchmark of a CLI agent's plan mode on 22 open-source tasks found the same 87% accuracy as one-shot prompting at about twice the cost and more time; scoring is not described. [S-0058]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| Accuracy 87% in plan mode [S-0058] | 87% one-shot [S-0058] | 22 tasks, 5 runs per mode [S-0058] | E2 |
| $2.65 per task in plan mode [S-0058] | $1.19 one-shot [S-0058] | Same tasks [S-0058] | E2 |

<details><summary>Claims and proof</summary>

- A benchmark compared three modes (one-shot, plan+resume, plan+clear) across 22 tasks on real codebases and reports that plan mode costs more and takes longer without improving accuracy [S-0058]. Quote (Page header): "we tested 3 modes (one-shot, plan+resume, plan+clear) across 22 tasks on real codebases like vLLM, bun, T3 Code, llama.cpp, unsloth, diffusers, transformers.js, and AI SDK. plan mode costs more, takes longer, and doesn't improve accuracy"
- The benchmark reports 5 runs per mode on 22 tasks in Claude Code using Sonnet 4.6 and Opus 4.6 [S-0058]. Quote (All results table header): "all results 22 tasks, 5 runs per mode in Claude Code using sonnet 4.6 + opus 4.6"
- The benchmark reports the same 87% accuracy for one-shot and plan mode [S-0058]. Quote (Accuracy panel): "accuracy same accuracy one-shot 87%vsplan mode 87%"
- The benchmark reports a cost per task of 1.19 US dollars for one-shot and 2.65 US dollars for plan mode, a 122% increase [S-0058]. Quote (Cost per task panel): "cost per task +122% pricier one-shot $1.19vsplan mode $2.65"
- The benchmark reports a time per task of 6.3 minutes for one-shot and 11.2 minutes for plan mode, 79% slower [S-0058]. Quote (Time per task panel): "time per task +79% slower one-shot 6.3minvsplan mode 11.2min"

</details>

<details><summary>Method, limits and confounders</summary>

The page states tasks, runs and modes but not how tasks were scored, gives no confidence intervals and has no date. Runpod Labs sells compute, not the agent tested. Plan mode was used without a person reviewing the plan, so it does not test human-reviewed planning. A separate benchmark by the authors of a process-discipline harness reports gains from structured planning and verification [S-0059]; see F-0027.

</details>

<details><summary>Small A/B test</summary>

On fifteen of your own tasks, run once with and once without plan mode. Compare first-pass success and cost, and note tasks where the plan caught a misunderstanding.

</details>

<details><summary>Sources</summary>

- S-0058: [Is plan mode worth it? (planmode-bench)](https://runpod-labs.github.io/planmode-bench) (Runpod Labs; harness-results; published undated (no date on the page), fetched 2026-12-23; [archive copy](https://web.archive.org/web/20260407172202/https://runpod-labs.github.io/planmode-bench/); sha256:e5c56851303ae42909a27641b2bae9b2f3a7d88f35de5885048ae0c8f10f87ab)

</details>
