<details><summary>Metadata</summary>

```yaml
id: X-0002
finding: F-0024
run_by: maintainers
status: planned
started: 2026-12-23
expected_completion: 2027-06-30
success_criteria: "Pre-registered: with the same agent and tasks, a spec whose size is matched to task complexity resolves more benchmark tasks than a uniformly heavy spec (H1), and at least as many as no spec while using fewer tokens than the heavy spec (H2)."
result:
```

</details>

# X-0002: does matching spec size to task size help? (planned, no results)

This is a planned test by the maintainers. **No result exists and none is claimed.** The start date above is the date the plan was registered on this site. The expected completion date is a provisional estimate, not a commitment: if the work has not run by then, this page will give a revised date with a reason or be marked abandoned. When a result exists it will be recorded here and on [F-0024](../findings/F-0024-spec-driven-development-evidence.md), whichever way it goes.

## Question

F-0024 records that no controlled comparison of spec-driven development exists. This test asks one narrow question: does choosing how much specification to write according to how complex the task is give better results than writing the same heavy spec for every task, or no spec?

## Design (as planned)

- Benchmark: SWE-bench Verified, using a hand-labelled subset of about 50 instances, each labelled with an expected level of task complexity (small, medium or large) by a written rubric. The subset may grow to 150 to 200 instances if an early signal justifies the cost. The final number of tasks will be stated before analysis.
- Conditions, each run on every task (a within-task design, so task difficulty cancels out):
  - C0: the problem statement only.
  - C1: a full heavy specification (requirements, design and task list) for every task, whatever its size.
  - C2: a specification whose size is chosen by a classifier that predicts the task's complexity level.
- Same agent, same model identifier and same temperature in all conditions. Task order randomised. Several seeds per task and condition, so variance can be estimated.
- Primary measure: share of tasks whose hidden gold tests pass after the agent's patch is applied, scored by the tests and not by a person. Secondary: tokens used, wall-clock time and incidents where the agent invented APIs or citations.
- Statistics: paired comparison of resolved outcomes across conditions (McNemar or equivalent), effect sizes with confidence intervals, a correction for the three pairwise comparisons, and the number of tasks and the stopping rule fixed before the first run.
- A pilot of 20 tasks with one seed comes first, to estimate variance and decide the full size.

## Hypotheses, to be fixed before any run

- H1 (primary): the size-matched spec (C2) resolves more tasks than the uniformly heavy spec (C1).
- H2: C2 resolves at least as many tasks as no spec (C0) while using fewer tokens than C1.
- H3 (secondary): the classifier's predicted complexity level correlates with human-labelled task scope.
- The null that must be respected: spec size has no significant effect on the resolve rate.

## Known limits of the plan

- One benchmark and one agent model; the benchmark is repair of issues in existing repositories, not building new software.
- The benchmark's public tasks may be present in model training data.
- The maintainers have an interest in the outcome, because they use size-matched specs in their own work. The pre-registration is meant to limit that bias.
