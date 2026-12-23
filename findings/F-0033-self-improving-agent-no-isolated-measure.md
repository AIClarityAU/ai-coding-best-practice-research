<details><summary>Metadata</summary>

```yaml
id: F-0033
title: "A self-modifying agent harness reports benchmark scores with evolution off and later retired its automatic reflection"
takeaway: "The project's own paper reports benchmark scores with core evolution off. Its measured memory gain is on one benchmark, and its repository later retired automatic post-task reflection. No source here measures self-evolution itself."
topic: orchestration
status: current
verdict: watch
evidence_level: E1
direction: "null"
practical_value: 2
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0071, S-0072, S-0073]
independent_sources: 0
vendor_only: true
replicated: false
controlled: false
public_harness: true
disclosed_methodology: true
tool_vendors: ["Ouroboros project authors"]
supersedes: []
superseded_by: []
retired_reason:
vocabulary_version: 2
decision_points: [harness-config]
applies_when: "A team considers letting an agent rewrite its own prompts, memory or harness automatically."
not_when: "The agent's prompts, memory and harness change only through human-reviewed commits."
prerequisites: [a way to measure agent success before and after each self-change]
effort: large
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
> **Vendor-run evidence only** (S-0071 by Ouroboros project authors (Razzhigaev et al.); S-0072 by Ouroboros project authors (Razzhigaev et al.); S-0073 by Ouroboros project authors (Razzhigaev et al.)). Every source was produced by the vendor of the tool assessed. No independent source confirms it, so it cannot rank above E1.
<!-- END GENERATED BANNERS -->
# A self-modifying agent harness reports benchmark scores with evolution off and later retired its automatic reflection

**Verdict: watch.** The project's own paper reports benchmark scores with core evolution off. Its measured memory gain is on one benchmark, and its repository later retired automatic post-task reflection. No source here measures self-evolution itself. [S-0071], [S-0072], [S-0073]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| 0.2301 with persistent memory, evolution off [S-0071] | 0.1960 in-context learning; 0.1855 Claude Code [S-0071] | CL-Bench, Sonnet 4.6, five rollouts [S-0071] | E1 |

<details><summary>Claims and proof</summary>

- The paper states that its benchmark campaigns use frozen seeds, while a separate deployment continues live evolution on a separate lineage [S-0071]. Quote (Introduction): "Benchmark campaigns use frozen seeds, while Hope continues live evolution on a separate lineage."
- The CL-Bench configuration lists persistent memory per rollout, delegation, web and vision off, one blocking improvement pass, and evolution off [S-0071]. Quote (Table 3, scaffold disclosures): "CL-Bench Sonnet 4.6; persistent memory per rollout; delegation, web, and vision off; one blocking improvement pass; evolution off."
- On CL-Bench with Sonnet 4.6 the authors report 0.2301, against 0.1960 for in-context learning and 0.1855 for Claude Code [S-0071]. Quote (Table of benchmark results): "CL-Bench Sonnet 4.6 0.2301 ICL: 0.1960; Claude Code: 0.1855"
- In that CL-Bench campaign, core evolution and task delegation were disabled, which the authors say isolates persistent memory more cleanly than the deployment case [S-0071]. Quote (Section on CL-Bench): "Core evolution and task delegation are disabled, which isolates persistent memory more cleanly than the deployment case."
- The deployment described in the paper reported 1,085 self-modification commits and 1,522 reviewed self-edit attempts, with a recent review block rate of 63.5% [S-0071]. Quote (Table 4, Hope deployment at a glance): "Self-modification commits 1,085 Agent-authored commit fraction 94.2% Reviewed self-edit attempts 1,522 Recent review block rate 63.5%"
- A commit in the repository retired automatic reflection, the register and nominations, and scratchpad knowledge extraction [S-0072]. Quote (Commit message): "Retire automatic reflection, register/nominations and scratchpad knowledge extraction, while preserving compression, biography drafts, explicit critics and opted-in Project evolution."
- That commit changed 143 files with 2,521 additions and 8,399 deletions [S-0072]. Quote (Commit summary): "143 files changed +2,521-8,399Lines changed: 2521 additions & 8399 deletions"
- The architecture document states that lessons, the pattern register and the improvement backlog are authored and never host-generated [S-0073]. Quote (Memory section): "Lessons, the Pattern Register and the improvement backlog are authored, never host-generated"
- The same document records the accepted cost that, with wakes off or after a crash, an experience may stay an unrecorded fact [S-0073]. Quote (Memory section): "The accepted cost: with wakes off or after a crash an experience may stay an unrecorded fact."

</details>

<details><summary>Method, limits and confounders</summary>

Every source here is the project's own paper or repository, so this is vendor-run evidence and no independent source confirms it. Four of the five scaffold-disclosure rows in the paper state that evolution was off, so those scores say nothing about whether self-evolution helps; the fifth row does not state a setting. The deployment counters are the authors' own. The repository sources show what the project changed; the stated reasons for the change are only what the commit message and the document say, and no measured effect of removing automatic reflection is reported. Dates for the commit and document are not shown on the fetched pages.

</details>

<details><summary>Small A/B test</summary>

Do not enable automatic self-modification first. Start by letting an agent propose changes to its own prompts or notes, have a person review each proposal, and record the task success rate for ten tasks before and after each accepted change.

</details>

<details><summary>Sources</summary>

- S-0071: [Ouroboros: A Self-Developing Frontier Coding Agent with Reviewed Core Evolution](https://arxiv.org/html/2608.08311v3) (Ouroboros project authors (Razzhigaev et al.); paper; v3, published 2026-08-08, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261223104011/https://arxiv.org/html/2608.08311v3); sha256:e9383f23f0404d1f0b5d093d57acd6818544319bd3629fb12ca5f115c231c4c7)
- S-0072: [Ouroboros repository, commit d3a8edc9: make lessons and backlog authored memory](https://github.com/razzant/ouroboros/commit/d3a8edc9) (Ouroboros project authors (Razzhigaev et al.); docs; undated (no date on the page), fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261223104048/https://github.com/razzant/ouroboros/commit/d3a8edc9); sha256:57efbd7758c10a95c957f9dc927e33d2078bd5ade7a9e3bf0ce04e31c1bf022c)
- S-0073: [Ouroboros repository, architecture document 06-agent-core at commit e41596c3](https://raw.githubusercontent.com/razzant/ouroboros/e41596c3/docs/architecture/06-agent-core.md) (Ouroboros project authors (Razzhigaev et al.); docs; undated (no date on the page), fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261223104126/https://raw.githubusercontent.com/razzant/ouroboros/e41596c3/docs/architecture/06-agent-core.md); sha256:e25c33ed62717318ac6e1b0c24bec0dddbd0e1e2da9dfb34eac332b638db23c3)

</details>
