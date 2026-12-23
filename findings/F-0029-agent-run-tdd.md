<details><summary>Metadata</summary>

```yaml
id: F-0029
title: "Telling the agent to do TDD itself: gains in greenfield app generation, none on issue fixes in existing repositories"
takeaway: "When the agent writes its own tests first, results split: large gains in one greenfield web-app study, but no significant change in issue resolution on SWE-bench Verified, more regressions for small models, and several times the tokens."
topic: methodology
status: current
verdict: test
evidence_level: E3
direction: "null"
practical_value: 4
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0062, S-0063, S-0064, S-0065]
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
vocabulary_version: 2
decision_points: [test-strategy]
applies_when: "A team is deciding whether to instruct agents to follow test-driven development on their own."
not_when: "People supply the tests before the agent starts; see F-0007."
prerequisites: [a test runner the agent can call]
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# Telling the agent to do TDD itself: gains in greenfield app generation, none on issue fixes in existing repositories

**Verdict: test.** When the agent writes its own tests first, results split: large gains in one greenfield web-app study, but no significant change in issue resolution on SWE-bench Verified, more regressions for small models, and several times the tokens. [S-0062, S-0063, S-0064, S-0065]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| 65.8% with agentic TDD [S-0062] | 31.3% without TDD [S-0062] | Greenfield web apps, Sonnet 4.6 [S-0062] | E3 |
| Resolved tasks differ by 0 to 13 of 500, not significant [S-0065] | Prompts encouraging or discouraging tests | SWE-bench Verified, six models [S-0065] | E3 |

<details><summary>Claims and proof</summary>

- With the ClaudeSDK agent, agentic TDD with Sonnet 4.6 reached 65.8% versus 31.3% without TDD, and incremental TDD with Qwen-3.5 reached 71.4% versus 23.3% [S-0062]. Quote (Section 5.2, RQ2 results): "For ClaudeSDK with Sonnet 4.6, Agentic-TDD achieves 65.8% versus 31.3% for Non-TDD, a gain of 34.5 percentage points. For ClaudeSDK with Qwen-3.5, Incremental reaches 71.4% versus 23.3% for Non-TDD (+48.0 pp)."
- On 100 SWE-bench Verified instances with Qwen3-Coder 30B, a graph-based test impact workflow cut the test-level regression rate from 6.08% to 1.82% [S-0063]. Quote (Section 1, key findings list): "70% regression reduction (100 instances, Qwen3-Coder 30B). TDAD reduced test-level regression rate from 6.08% to 1.82%"
- In the same study, a TDD prompt without graph context raised the test-level regression rate to 9.94% [S-0063]. Quote (Abstract): "A surprising finding is that test-driven development (TDD) prompting alone increased regressions (9.94%), revealing that smaller models benefit more from contextual information (which tests to verify) than from procedural instructions (how to do TDD)."
- In a small exploration, TDD-instructed runs used 8.50 times (small tasks), 2.96 times (medium) and 4.89 times (large) the total tokens of runs without TDD instructions, with 2 to 6 runs per cell [S-0064]. Quote (Appendix, Token usage across all batches table): "Small 119,815 (n=2) 1,018,245 (n=2) 8.50x Medium 736,486 (n=2) 2,181,105 (n=6) 2.96x Large 253,621 (n=2) 1,239,408 (n=2) 4.89x"
- With prompts that encouraged or discouraged writing new tests, resolved-task totals differed by 0 to 13 out of 500 per model with no statistically significant difference, while API calls or token use differed substantially for three models [S-0065]. Quote (Abstract): "Resolved-task totals differ by 0–13 out of 500 per model, with no statistically significant difference, while API calls or token use differ substantially for three models."

</details>

<details><summary>Method, limits and confounders</summary>

The greenfield gain comes from the authors' own framework on small samples. The regression study used small local models on SWE-bench Verified. The Thoughtworks exploration is informal, with a handful of runs per cell, quality judged by a model, and no date on the page. The large study of test writing is on Python issue fixes with one lightweight scaffold. The difference from F-0007: there, people or benchmarks supply the tests first; here, the agent is told to write them.

</details>

<details><summary>Small A/B test</summary>

On twenty tickets with an existing test suite, alternate between instructing the agent to write failing tests first and giving no test instruction. Compare first-pass success, regressions caught in CI and tokens.

</details>

<details><summary>Sources</summary>

- S-0062: [From Runnable Code to Shippable Applications: Test-Driven Development for Full-Stack Web Application Generation](https://arxiv.org/html/2605.17242v1) (Chinese University of Hong Kong; Columbia University; Singapore Management University; preprint; v1, published 2026-05-17, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20260519040559/https://arxiv.org/html/2605.17242v1); sha256:c1ef03fa18b81e832f8ad0e0cfe0bcb2c453aa4c300e7d470a71140c312b4e99)
- S-0063: [TDAD: Test-Driven Agentic Development - Reducing Code Regressions in AI Coding Agents via Graph-Based Impact Analysis](https://arxiv.org/html/2603.17973v1) (Universidad ORT Uruguay; preprint; v1, published 2026-03-18, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20260518141659/https://arxiv.org/html/2603.17973v1); sha256:f839433d92fae71f84c19ac521d72e822fc689dff251b4c51918309d09f3b885)
- S-0064: [TDD inside the agent loop - theater or actual value?](https://martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html) (Thoughtworks (Birgitta Boeckeler); blog; published undated (no date on the page), fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261214125825/https://martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html); sha256:7d69bfe88da11cba1d0382558eea6cbb4f4c4c4736591561a860a3f2d7936cd1)
- S-0065: [Rethinking the Value of Agent-Generated Tests for LLM-Based Software Engineering Agents](https://arxiv.org/html/2602.07900) (Singapore Management University; Shanghai Jiao Tong University; University of Edinburgh; preprint; v3, published 2026-02, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261223041544/https://arxiv.org/html/2602.07900); sha256:a4ba9258ad7f42d1883d281ca76967a127d222102c25683e9021eaa7216056bd)

</details>
