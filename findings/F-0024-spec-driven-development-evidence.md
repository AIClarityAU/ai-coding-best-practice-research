<details><summary>Metadata</summary>

```yaml
id: F-0024
title: "Spec-driven development: no rigorous comparison yet; the available evidence is mixed"
takeaway: "No controlled study compares spec-driven development with other ways of working with agents. A large observational study found spec artifacts did not reduce defects; one non-pre-registered blog benchmark favoured spec tools on defects."
topic: methodology
status: current
verdict: watch
evidence_level: E2
direction: "null"
practical_value: 3
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-06-23
sources: [S-0054, S-0055, S-0056]
independent_sources: 3
vendor_only: false
replicated: false
controlled: false
public_harness: false
disclosed_methodology: true
tool_vendors: [GitHub, Amazon]
supersedes: []
superseded_by: []
retired_reason:
vocabulary_version: 2
decision_points: [project-start, major-refactor]
applies_when: "A team is deciding whether to adopt a spec-driven tool or workflow for agent work and wants to know what evidence exists."
not_when: "The team has already measured spec-first against its current workflow on its own tickets."
prerequisites: []
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
> **Test in progress**, result expected about 2027-06-30. See [X-0002](../experiments/X-0002-proportional-spec-ceremony-planned.md).
<!-- END GENERATED BANNERS -->
# Spec-driven development: no rigorous comparison yet; the available evidence is mixed

**Verdict: watch.** No controlled study compares spec-driven development with other ways of working with agents. A large observational study found spec artifacts did not reduce defects; one non-pre-registered blog benchmark favoured spec tools on defects. [S-0054, S-0055, S-0056]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| Defect introduction -0.6 pp, p = 0.133 [S-0054] | PRs without specification artifacts | 88,052 PRs in 119 repositories [S-0054] | E2 |
| 0.46 defects per merged ticket across spec arms [S-0055] | 0.86 for the no-spec control [S-0055] | 50 private Python tickets per arm [S-0055] | E2 |

<details><summary>Claims and proof</summary>

- After propensity score matching, defect introduction differed by -0.6 percentage points (p = 0.133) between pull requests with and without specification artifacts, which the author describes as indistinguishable [S-0054]. Quote (Abstract, Results): "After propensity score matching on just-in-time risk profiles, spec'd and unspec'd PRs are indistinguishable in defect introduction (-0.6 percentage points (pp), p = 0.133)."
- The study tested five hypotheses derived from SDD vendor claims against 88,052 pull requests across 119 open-source repositories [S-0054]. Quote (Abstract, Method): "We test five hypotheses derived from SDD vendor claims against 88,052 pull requests across 119 open-source repositories."
- In Uvik Software's benchmark, the OpenSpec arm merged 42 of 50 production Python tickets and the no-spec control merged 36 [S-0055]. Quote (Key findings list): "The Uvik Software SDD Benchmark found that OpenSpec merged 42 of 50 production Python tickets and the no-spec control merged 36."
- Uvik Software reports that blind reviewers logged 0.86 defects per merged ticket for the no-spec control and 0.46 for the spec arms together [S-0055]. Quote (Section: Spec-driven development vs vibe coding: what the control showed): "In this benchmark, blind reviewers logged 0.86 defects per merged ticket for the control and 0.46 for the spec arms together."
- The study included interviews with 21 practitioners, eight of them tool makers, and an analysis of 266 repositories in a released corpus of 470,795 spec files from 73,030 public GitHub repositories [S-0056]. Quote (Abstract): "interviews with 21 practitioners, including eight tool makers, and 266 active and popular repositories in SpecMine, a corpus of 470,795 spec files from 73,030 public GitHub repositories that we release."

</details>

<details><summary>Method, limits and confounders</summary>

Is spec-driven development the best way to work with agents? The evidence does not say. The observational study measured specification artifacts in ordinary pull requests (mostly links to tickets), not the output of spec-driven tools, which no sampled repository committed. The blog benchmark is the only head-to-head with numbers: one team, one model, private tickets, not pre-registered, no confidence intervals, one tool run in a different environment from the others, and its merge-rate gaps sit inside the noise band it states; Uvik does not make the tools compared. The qualitative study reports practitioners finding more reliable agent behaviour alongside higher planning and review cost, without effect sizes. Until a controlled comparison exists, no methodology can be ranked above another on evidence. Related: F-0028 and F-0026.

</details>

<details><summary>Small A/B test</summary>

On twenty comparable tickets, alternate between writing a short spec first and prompting directly. Compare merged-first-time rate, review rework, escaped defects and total time including spec writing.

</details>

<details><summary>Sources</summary>

- S-0054: [Specification Artifacts in Open-Source Pull Request Workflows Do Not Reduce Defects](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.84) (Independent researcher (ESEM 2026); paper; published 2026-10-05, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261216093833/https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.84); sha256:be9acdad2bd5822095576421fc91b68a2d1eea35099bdadb5deb7bcdecb56c54)
- S-0055: [Spec-Driven Development Benchmark 2026: Spec Kit vs Kiro vs BMAD vs OpenSpec vs No Spec on 50 Production Python Tickets](https://uvik.net/blog/spec-driven-development-benchmark/) (Uvik Software; blog; published 2026-12-13, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261125111735/https://uvik.net/blog/spec-driven-development-benchmark/); sha256:62bc96e35e134129f6d25c24f4dcb6c020a1077b3569d54e22f4be0bb9db8e29)
- S-0056: [Spec-Driven Development as Prescribed and as Practiced](https://arxiv.org/abs/2608.25202) (Carnegie Mellon University; Google; preprint; v5, published 2026-08-25, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261202050711/https://arxiv.org/abs/2608.25202); sha256:7b0e698be43f2379c3c241d0d038aff40fb3828188ab13b7f8f55ce6c763bbe7)

</details>
