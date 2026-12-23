<details><summary>Metadata</summary>

```yaml
id: F-0006
title: "Check agent-generated code for security separately from functional tests"
takeaway: "Three independent studies found that agent-generated code that passes functional checks is often insecure, and one found security hints in the prompt did not fix it; add a separate security check."
topic: verification
status: current
verdict: adopt
evidence_level: E3
direction: negative
practical_value: 5
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0009, S-0010, S-0011]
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
decision_points: [ci-setup, review-process]
applies_when: "Agent-written code reaches production or handles user data, authentication or untrusted input."
not_when: "Throwaway prototypes that never handle real users or data."
prerequisites: [a security scanner or a security review step]
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# Check agent-generated code for security separately from functional tests

**Verdict: adopt.** Three independent studies found that agent-generated code that passes functional checks is often insecure, and one found security hints in the prompt did not fix it; add a separate security check. [S-0009, S-0010, S-0011]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| 11.8% of solutions secure [S-0009] | 57% functionally correct [S-0009] | 186 tasks (SusVibes) [S-0009] | E3 |

<details><summary>Claims and proof</summary>

- For SWE-Agent with Claude 4 Sonnet, 57% of solutions were functionally correct but only 11.8% were secure [S-0009]. Quote (Abstract): "Although 57% of the solutions from SWE-Agent with Claude 4 Sonnet are functionally correct, only 11.8% are secure."
- Adding vulnerability hints to the feature request did not mitigate the security issues [S-0009]. Quote (Abstract): "Further experiments demonstrate that preliminary security strategies, such as augmenting the feature request with vulnerability hints, cannot mitigate these security issues."
- The best-performing agent produced 23.8% correct and secure solutions on SecureVibeBench [S-0010]. Quote (Abstract): "even the best-performing one, produces merely 23.8\% correct and secure solutions on SecureVibeBench."
- An audit of 200 publicly deployed applications built with Claude Code or Lovable found 1,186 vulnerabilities [S-0011]. Quote (Abstract): "We collect 9,041 open-source applications developed using popular AI agents (Claude Code and Lovable), and audit 200 publicly deployed applications, uncovering 1,186 vulnerabilities."
- 91.0% of the audited applications had at least one vulnerability [S-0011]. Quote (Abstract): "91.0\% of audited applications contain at least one vulnerability"

</details>

<details><summary>Method, limits and confounders</summary>

The two benchmarks measure security against known vulnerable implementations; the deployed-app audit has no human-written comparison group, so it shows prevalence, not that agents are worse than people. No study here measures how much a separate security check reduces the problem.

</details>

<details><summary>Sources</summary>

- S-0009: [Is Vibe Coding Safe? Benchmarking Vulnerability of Agent-Generated Code in Real-World Tasks](https://arxiv.org/abs/2512.03262) (v4, first submitted 2025-12-02, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261216214136/https://arxiv.org/abs/2512.03262); sha256:f609e48ff7082732e0a3bd3e04d48b2b5f82e50a6bd636f6b5801aa75125c543)
- S-0010: [SecureVibeBench](https://arxiv.org/abs/2509.22097) (v5, first submitted 2025-09-26, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261113041843/https://arxiv.org/abs/2509.22097); sha256:7baa51fc9f8f8fde45c056c24bf8cf92d28a32629d0fdc7a24d2bcbc2791d79d)
- S-0011: [Understanding the (In)Security of Vibe-Coded Applications](https://arxiv.org/abs/2606.23130) (v4, first submitted 2026-06-22, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261221170733/https://arxiv.org/abs/2606.23130); sha256:c53034e794e65f108e8addeaa6757ea59be80a390a677097787d4869e1bd35c8)

</details>
