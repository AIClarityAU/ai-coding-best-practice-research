<details><summary>Metadata</summary>

```yaml
id: F-0001
title: "Example: write the spec before the code"
takeaway: "A short written spec before coding lowered failed builds in one controlled study."
topic: planning
status: current
verdict: adopt
evidence_level: E4
direction: positive
practical_value: 4
first_published: 2027-01-04
last_verified: 2027-01-04
review_by: 2027-05-01
sources: [S-0001, S-0003]
independent_sources: 1
vendor_only: false
replicated: false
controlled: true
public_harness: false
disclosed_methodology: true
tool_vendors: [ExampleVendor]
supersedes: [F-0002]
superseded_by: []
retired_reason:
vocabulary_version: 1
decision_points: [project-start, major-refactor]
applies_when: "The team has no written plan step before an agent starts coding."
not_when: "Tasks are one-line fixes."
prerequisites: [a place to keep the spec]
effort: small
reversible: true
amendments:
  - "2027-01-11: added a vendor post S-0003 on the same technique"
```

</details>

# Example: write the spec before the code

**Verdict: adopt.** Writing a short spec before the agent codes lowered failed builds.

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| 12% failed builds [S-0001] | 20% | 40 tasks | E4 |

<details><summary>Method and sources</summary>

Failed builds fell from 20% to 12% across 40 tasks [S-0001]. Source: [Example study](https://example.org/study-a).

</details>
