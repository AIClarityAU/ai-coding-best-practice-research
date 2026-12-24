<details><summary>Metadata</summary>

```yaml
id: F-0007
title: "Give the agent tests before it writes the code"
takeaway: "Two benchmark studies found that giving models test cases before generation raised correctness at function and class level; repository-scale agent work is not yet measured."
topic: verification
status: current
verdict: test
evidence_level: E3
direction: positive
practical_value: 3
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0012, S-0013, S-0066]
independent_sources: 3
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
decision_points: [test-strategy]
applies_when: "The team can write or select tests for a change before asking an agent to implement it."
not_when: "The behaviour is exploratory and the tests cannot be written first."
prerequisites: [tests that state the intended behaviour]
effort: small
amendments:
  - "2026-12-23: Added TDFlow: supplying human-written tests to a test-driven repair workflow gave high resolve rates on SWE-bench at repository scale."
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# Give the agent tests before it writes the code

**Verdict: test.** Two benchmark studies found that giving models test cases before generation raised correctness at function and class level; repository-scale agent work is not yet measured. [S-0012, S-0013]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| Class-level correctness up 12 to 26 points [S-0012] | Best direct-generation strategy | Eight LLMs on ClassEval-TDD [S-0012] | E3 |

<details><summary>Claims and proof</summary>

- Across eight LLMs, a class-level test-driven framework improved class-level correctness by 12 to 26 absolute points over the strongest direct-generation baseline [S-0012]. Quote (Abstract): "across eight LLMs and compare against the strongest direct-generation baseline (the best of holistic, incremental, and compositional strategies). Our class-level TDD framework consistently improves class-level correctness by 12 to 26 absolute points"
- On MBPP and HumanEval, including test cases with the problem statement led to higher success than the problem statement alone [S-0013]. Quote (Abstract): "We experimented with established function-level code generation benchmarks such as MBPP and HumanEval. Our results consistently demonstrate that including test cases leads to higher success in solving programming challenges."
- When given human-written tests, TDFlow reached an 88.8% pass rate on SWE-Bench Lite (27.8% absolute above the next best system) and 94.3% on SWE-Bench Verified [S-0066]. Quote (Abstract): "When provided human-written tests, TDFlow attains 88.8% pass rate on SWE-Bench Lite (an absolute improvement of 27.8% over the next best system) and 94.3% on SWE-Bench Verified."
- Manual inspection of 800 TDFlow runs found 7 instances of test hacking, which were counted as failures [S-0066]. Quote (Abstract): "Manual inspection of the 800 TDFlow runs within SWE-Bench Lite and Verified uncover only 7 instances of test hacking, which were subsequently counted as failures."

</details>

<details><summary>Method, limits and confounders</summary>

Both studies use function- or class-level benchmarks, not multi-file repository tasks run by an agent. The earlier study's abstract gives no effect size.

Amendment 2026-12-23: a repository-scale workflow given human-written tests resolved most SWE-bench Lite and Verified tasks [S-0066], which narrows the earlier gap on repository-scale evidence. The headline rates assume good tests are supplied; they do not show the value of asking the agent to write its own tests (see F-0029). The verdict stays test.

</details>

<details><summary>Small A/B test</summary>

On a set of comparable tickets, alternate between giving the agent the tests first and asking it to write code and tests together. Compare first-pass test success, review rework and escaped defects.

</details>

<details><summary>Sources</summary>

- S-0012: [Scaling Test-Driven Code Generation from Functions to Classes: An Empirical Study](https://arxiv.org/abs/2602.03557) (v1, first submitted 2026-02-03, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261205052125/https://arxiv.org/abs/2602.03557); sha256:d701d1a61b0e80e0b9f1542fed7c543dd6f5e02582b160310b6b04d18970b844)
- S-0013: [Test-Driven Development for Code Generation](https://arxiv.org/abs/2402.13521) (v2, first submitted 2024-02-21, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261124131052/https://arxiv.org/abs/2402.13521); sha256:2a25958998eee58773de58262ec2f274018c4c512ef08c17cd725b7512106fcf)
- S-0066: [TDFlow: Agentic Workflows for Test Driven Development](https://arxiv.org/abs/2510.23761) (Authors listed on the arXiv page (EACL 2026); preprint; v2, published 2025-10-27, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261204005820/https://arxiv.org/abs/2510.23761); sha256:b6e4ad14eecbab94593d96fc9b72db23a59dab20cd79ff0fe5f4d2d63b22c822)

</details>
