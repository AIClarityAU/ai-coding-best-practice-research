<details><summary>Metadata</summary>

```yaml
id: F-0022
title: "Agentic search is not automatically better than plain retrieval for code questions"
takeaway: "On a repository question-answering benchmark, plain semantic search beat planner-plus-subagent search on correctness at under half the cost; another study found keyword search with model-written identifiers matched dense retrieval."
topic: frameworks
status: current
verdict: watch
evidence_level: E2
direction: negative
practical_value: 3
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0049, S-0050]
independent_sources: 2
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
applies_when: "A team is choosing how its agent finds code: embeddings, keyword search or multi-step agentic search."
not_when: "The task needs edits across many files rather than answering a question."
prerequisites: []
effort: medium
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# Agentic search is not automatically better than plain retrieval for code questions

**Verdict: watch.** On a repository question-answering benchmark, plain semantic search beat planner-plus-subagent search on correctness at under half the cost; another study found keyword search with model-written identifiers matched dense retrieval. [S-0049, S-0050]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| 65.2% correct with semantic search [S-0049] | 46.2% with deep agentic search [S-0049] | SWE-QA questions [S-0049] | E2 |

<details><summary>Claims and proof</summary>

- On the SWE-QA repository question-answering benchmark, semantic search over a prebuilt vector index answered 65.2% of questions correctly against 46.2% for deep agentic search (planner delegating to a subagent), and produced each correct answer at less than half the cost [S-0049]. Quote (Abstract): "Semantic search answered 65.2% of questions correctly against 46.2% for deep agentic search, and it produced each correct answer at less than half the cost."
- In the authors failure taxonomy for deep agentic search, 41.8% of its failures occurred at the hand-off between the planner and its sub-agent, usually silently with a confident wrong answer [S-0049]. Quote (Abstract): "the single largest share of its failures, 41.8%, occurred at the hand-off between the planner and its sub-agent, and these were usually silent, ending in a fluent and confident answer that was wrong"
- On a preregistered repository-level code-search benchmark, expanding queries with LLM-written identifiers (generate-then-grep) helped BM25 far more than dense retrieval and let BM25 match dense retrieval in every Python pool [S-0050]. Quote (Abstract): "Expanding the query with LLM-written identifiers (generate-then-grep) helps BM25 far more than dense retrieval, letting it match dense retrieval in every Python pool, even on pull requests opened after the LLM was released."

</details>

<details><summary>Method, limits and confounders</summary>

Both are read from abstract pages; question counts and models are not on them. The first study is read-only question answering, not code editing, and is under review. The second is a retrieval benchmark, not an end-to-end agent task, and gives no effect size in its abstract.

</details>

<details><summary>Small A/B test</summary>

For your agent's code search, compare keyword search, embeddings and agentic search on thirty real questions about your repository with known answers. Record correctness and cost.

</details>

<details><summary>Sources</summary>

- S-0049: [Deep Agentic Search for Repository-Level Code Question Answering: An Empirical Study](https://arxiv.org/abs/2608.01507) (Authors listed on the arXiv page (not a tool vendor); preprint; v1, published 2026-08-02, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261103140236/https://arxiv.org/abs/2608.01507); sha256:bbbec339556c4f2fe9049975f4c29ebb801dd7f888066ccf397285f3ed8e96b6)
- S-0050: [Embeddings vs. Grep: Rethinking the Dense Advantage in Code Search](https://arxiv.org/abs/2611.20455) (Authors listed on the arXiv page (not a tool vendor); preprint; v1, published 2026-11-16, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261127211922/https://arxiv.org/abs/2611.20455); sha256:a1524be43547252e5685b35d304d5e8facee75ba5c48f3bc42b3eddc5c499039)

</details>
