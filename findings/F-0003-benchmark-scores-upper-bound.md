<details><summary>Metadata</summary>

```yaml
id: F-0003
title: "Treat public coding-benchmark scores as an upper bound when choosing a tool"
takeaway: "Four independent studies found that public coding-benchmark scores can be inflated by memorisation, weak tests and task defects; check a tool on your own tasks before relying on a score."
topic: evals
status: current
verdict: adopt
evidence_level: E3
direction: negative
practical_value: 4
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0003, S-0004, S-0005, S-0006]
independent_sources: 4
vendor_only: false
replicated: false
controlled: false
public_harness: true
disclosed_methodology: true
tool_vendors: []
supersedes: []
superseded_by: []
retired_reason:
vocabulary_version: 1
decision_points: [harness-config, test-strategy]
applies_when: "A team compares coding agents or models using public leaderboard scores such as SWE-bench Verified."
not_when: "The team already evaluates tools on its own held-out tasks."
prerequisites: [a small set of the team's own tasks with known-good fixes]
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# Treat public coding-benchmark scores as an upper bound when choosing a tool

**Verdict: adopt.** Four independent studies found that public coding-benchmark scores can be inflated by memorisation, weak tests and task defects; check a tool on your own tasks before relying on a score. [S-0003, S-0004, S-0005, S-0006]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| Reported resolution rates inflated by 6.2 points [S-0004] | Rates after stronger patch validation | Patches from three tools on SWE-bench Verified [S-0004] | E3 |

<details><summary>Claims and proof</summary>

- Models identified buggy file paths from the issue text alone with up to 76% accuracy on SWE-Bench tasks, against up to 53% on tasks from repositories outside SWE-Bench [S-0003]. Quote (Abstract): "We show that state-of-the-art models achieve up to 76% accuracy in identifying buggy file paths using only issue descriptions, without access to repository structure. This performance is merely up to 53% on tasks from repositories not included in SWE-Bench"
- SWE-bench patch validation counted 7.8% of all patches as correct although they failed the developer-written test suite [S-0004]. Quote (Abstract): "which causes 7.8% of all patches to count as correct while failing the developer-written test suite."
- The combined weaknesses inflated reported resolution rates by 6.2 absolute percentage points [S-0004]. Quote (Abstract): "Combined, the different weaknesses lead to an inflation of reported resolution rates by 6.2 absolute percent points."
- Insufficient test cases and similar design issues can under- or overestimate agent performance by up to 100% in relative terms [S-0005]. Quote (Abstract): "For example, SWE-bench Verified uses insufficient test cases, while TAU-bench counts empty responses as successful. Such issues can lead to under- or overestimation of agents' performance by up to 100% in relative terms."
- Audits of the SWE-Bench Pro public split repaired or retired 480 of its 731 tasks [S-0006]. Quote (Abstract): "Agentic audits, expert adjudication and blind re-implementation repaired or retired 480 of the 731 tasks"

</details>

<details><summary>Method, limits and confounders</summary>

Each study finds a different mechanism (memorisation, weak validation, task defects); together they show scores overstate ability, not by how much for a given tool. The SWE-Bench Pro V2 audit was run by the benchmark's own authors on their own benchmark. The public harness behind the E3 level is the released SWE-Bench Pro V2 benchmark [S-0006].

</details>

<details><summary>Sources</summary>

- S-0003: [The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason](https://arxiv.org/abs/2506.12286) (v4, first submitted 2025-06-14, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261109075450/https://arxiv.org/abs/2506.12286); sha256:fc3e95312883a300a9945d670f2624d87c454a17efe2d74cfe5a833101752c8c)
- S-0004: [Are "Solved Issues" in SWE-bench Really Solved Correctly? An Empirical Study](https://arxiv.org/abs/2503.15223) (v2, first submitted 2025-03-19, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261202203341/https://arxiv.org/abs/2503.15223); sha256:9f6675ad79fc247be6024a65318760aac26555ed7767df43acbd681be84a4dd2)
- S-0005: [Establishing Best Practices for Building Rigorous Agentic Benchmarks](https://arxiv.org/abs/2507.02825) (v5, first submitted 2025-07-03, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261211014526/https://arxiv.org/abs/2507.02825); sha256:fb771cee85217b4466c6aa978241a16c7b3c69a2caec9bbdf31385880cbec6dc)
- S-0006: [SWE-Bench Pro V2: A Cleaner, Harder-to-Game Coding Benchmark](https://arxiv.org/abs/2610.24206) (v2, first submitted 2026-10-16, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261215093126/https://arxiv.org/abs/2610.24206); sha256:b0c4a3175fc95cf4baf218445ea250a2d73150c1fc35a06bf5224be391044819)

</details>
