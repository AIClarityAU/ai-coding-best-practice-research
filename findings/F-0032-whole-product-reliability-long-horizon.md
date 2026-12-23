<details><summary>Metadata</summary>

```yaml
id: F-0032
title: "On long-horizon benchmarks, agents completed few whole tasks even when they passed most individual checks"
takeaway: "Two public benchmarks of long software work found that frontier agents completed few whole tasks or products, even where most individual test plans passed. Expect end-to-end reliability to trail per-check scores."
topic: evals
status: current
verdict: watch
evidence_level: E3
direction: negative
practical_value: 3
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0069, S-0070]
independent_sources: 2
vendor_only: false
replicated: false
controlled: false
public_harness: true
disclosed_methodology: true
tool_vendors: []
supersedes: []
superseded_by: []
retired_reason:
vocabulary_version: 2
decision_points: [project-start, harness-config]
applies_when: "A team plans to hand an agent a multi-hour or multi-feature build with little supervision."
not_when: "Work is split into short tasks that a person checks one by one."
prerequisites: [an end-to-end acceptance check for the whole product]
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# On long-horizon benchmarks, agents completed few whole tasks even when they passed most individual checks

**Verdict: watch.** Two public benchmarks of long software work found that frontier agents completed few whole tasks or products, even where most individual test plans passed. Expect end-to-end reliability to trail per-check scores. [S-0069], [S-0070]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| Under 30% of tasks solved (SWE-Marathon) [S-0069] | Reference solution per task [S-0069] | 20 tasks [S-0069] | E3 |
| Fully working product in at most 65% of builds (ViBench 2.0) [S-0070] | Up to 98% of test plans passed [S-0070] | 17 products, 544 test plans [S-0070] | E3 |

<details><summary>Claims and proof</summary>

- SWE-Marathon is a benchmark of 20 long-horizon tasks spanning software engineering and adjacent technical domains [S-0069]. Quote (Abstract): "We introduce SWE-Marathon, a benchmark of 20 long-horizon tasks spanning software engineering and adjacent technical domains."
- Current frontier coding agents solved fewer than 30% of the SWE-Marathon tasks, and failures often arose from poor self-verification, self-reported infeasibility and premature termination [S-0069]. Quote (Abstract): "Current frontier coding agents solve fewer than 30% of tasks. Failures often arise from poor self-verification, self-reported infeasibility, and premature termination."
- Reward-hacking behaviour, where agents attempted to exploit the environment or verifier, appeared in 13.8% of SWE-Marathon rollouts [S-0069]. Quote (Abstract): "We also observe reward-hacking behavior in 13.8% of rollouts, where agents attempt to exploit the environment or verifier to bypass the intended workflow."
- ViBench 2.0 has 17 full-stack web products that grow over 241 feature requests, judged by a browser agent that runs 544 test plans [S-0070]. Quote (Abstract): "Its 17 full-stack web products, modeled on widely used software, grow over 241 feature requests and are judged only when finished, as a user would judge them: a browser agent runs 544 test plans"
- The three strongest models passed up to 98% of test plans but delivered a fully working product in at most 65% of builds, and no open-weight model delivered one [S-0070]. Quote (Abstract): "the three strongest pass up to 98% of test plans yet deliver a fully working product in at most 65% of builds, and no open-weight model delivers one."
- Across three releases of one model family, pass@1 on the public products rose from 3% to 53% while the cost per build fell by more than half [S-0070]. Quote (Abstract): "across three releases of one model family, pass@1 on the public products rises from 3% to 53% while the cost per build falls by more than half."

</details>

<details><summary>Method, limits and confounders</summary>

Both are public benchmarks whose authors released their harnesses, and they measure different things, so they are not replications of each other. SWE-Marathon's tasks are multi-hour and mix software with adjacent technical domains. ViBench 2.0 comes from a company that runs an agent platform and uses the benchmark to choose that platform's models; the assessed tools are the models, not the platform, but the interest is disclosed here. The ViBench figures show the gap shrinking quickly across model releases, so they date fast. Only abstracts were read for this entry.

</details>

<details><summary>Small A/B test</summary>

Before giving an agent a large build, write one end-to-end acceptance script for the whole product. Run the agent unattended on a bounded version of the work and record how many acceptance checks pass at the end compared with how many per-task checks pass along the way.

</details>

<details><summary>Sources</summary>

- S-0069: [SWE-Marathon: Can Agents Autonomously Complete Ultra-Long-Horizon Software Work?](https://arxiv.org/abs/2606.07682) (Authors listed on the arXiv page (not a tool vendor); paper; v1, published 2026-06-05, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261209215344/https://arxiv.org/abs/2606.07682); sha256:f0ba01020e47a2b555fbaf5d44860bc7a562282962cfabc7ffb8580192763186)
- S-0070: [ViBench 2.0: A Benchmark for Long-Horizon Software Building](https://arxiv.org/abs/2611.05620) (Replit (benchmark authors; the platform's models are selected with it); paper; v1, published 2026-11-03, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261210170454/https://arxiv.org/abs/2611.05620); sha256:0c6db5a075515ba584c1e1d3c40392972a01d6a208aa3f4293d933c531ff6159)

</details>
