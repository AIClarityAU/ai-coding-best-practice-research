<details><summary>Metadata</summary>

```yaml
id: F-0030
title: "Benchmark-passing agent patches were merged by maintainers far less often than the grader implied"
takeaway: "Maintainers of three open-source repositories reviewed agent patches and merged far fewer than the automated benchmark grader accepted. Check whether passing the tests means a patch would be merged."
topic: evals
status: current
verdict: test
evidence_level: E2
direction: negative
practical_value: 4
first_published: 2026-12-23
last_verified: 2026-12-23
review_by: 2027-03-23
sources: [S-0067]
independent_sources: 1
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
decision_points: [review-process, ci-setup]
applies_when: "A team uses an automated benchmark or test pass rate to judge whether agent patches are mergeable."
not_when: "Agent output already goes through human maintainer review before any decision relies on it."
prerequisites: [a few maintainers able to review sample patches]
effort: small
reversible: true
```

</details>

<!-- BEGIN GENERATED BANNERS -->
<!-- END GENERATED BANNERS -->
# Benchmark-passing agent patches were merged by maintainers far less often than the grader implied

**Verdict: test.** Maintainers of three open-source repositories reviewed agent patches and merged far fewer than the automated benchmark grader accepted. Check whether passing the tests means a patch would be merged. [S-0067]

| Outcome | Baseline | Sample | Evidence |
|---|---|---|---|
| About 24.2 percentage points lower merge rate than grader pass rate [S-0067] | Automated SWE-bench grader pass rate [S-0067] | 296 agent PRs, 4 maintainers, 3 repositories [S-0067] | E2 |

<details><summary>Claims and proof</summary>

- Four active maintainers from three SWE-bench Verified repositories reviewed 296 AI-generated pull requests [S-0067]. Quote (Methods): "we had 4 active maintainers from 3 SWE-bench Verified repositories review 296 AI-generated pull requests (PRs)."
- Maintainers named one of three core reasons when they requested changes: core functionality failure, a patch that breaks other code, or code quality issues [S-0067]. Quote (Methods): "provide the core reason they were requesting changes: core functionality failure, patch breaks other code or code quality issues."
- The automated grader's pass rate was on average about 24.2 percentage points higher than the maintainers' merge decision, with a standard error of 2.7 [S-0067]. Quote (Results): "the automated grader is on average about 24.2 percentage points (standard error: 2.7) higher than the maintainer merge decision."
- The main results are normalised by a golden baseline, a 68% maintainer merge rate on human patches [S-0067]. Quote (Appendix, raw pass rates): "The main results normalize by the golden baseline (68% maintainer merge rate on human patches)."
- In the raw, unnormalised pass rates, maintainer merge rates were roughly one-third to one-half of the automated grader pass rates [S-0067]. Quote (Appendix, raw pass rates): "Figure 4 shows raw, unnormalized pass rates. Under this specification, maintainer merge rates are roughly one-third to one-half of automated grader pass rates"
- For Claude Sonnet 4.5 the automated grader implied a time horizon of about 50 minutes and maintainer review about 8 minutes, a gap of roughly 7 times [S-0067]. Quote (Appendix A9, time horizon analysis): "Claude Sonnet 4.5 has an approximately 50-minute time horizon according to the automated grader but only about an 8-minute time horizon according to maintainers—roughly a 7× overstatement."
- METR says it is not claiming that agents have a capability limitation that prevents them from passing maintainer review [S-0067]. Quote (Limitations): "We are not claiming that agents have a capability limitation that prevents them from passing maintainer review."
- METR notes that models had one attempt at submitting a solution, while human developers usually iterate with feedback [S-0067]. Quote (Limitations): "While models only have one attempt at submitting a solution, human developers iterate with feedback in most cases."

</details>

<details><summary>Method, limits and confounders</summary>

One organisation ran this study on its own design: four maintainers, three repositories, patches from several models released over time. Maintainer judgement is subjective, which METR addresses by re-submitting human-written patches that were actually merged as a noise baseline. The newest model reviewed is Claude Sonnet 4.5, so the size of the gap for later models is not measured here. METR calls its estimate of the trend in the gap noisy and treats the level difference as its robust result. No public data release is recorded in this page. This is a related but separate point from F-0003, which covers benchmark inflation from memorisation, weak tests and task defects.

</details>

<details><summary>Small A/B test</summary>

Take twenty agent patches that pass your own tests. Ask two reviewers who maintain the code to say, without seeing the test result, whether they would merge each. Compare the merge rate with the test pass rate and note the reasons given for rejection.

</details>

<details><summary>Sources</summary>

- S-0067: [Many SWE-bench-passing PRs would not be merged into main](https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/) (METR; blog; published 2026-03-10, fetched 2026-12-23; [archive copy](https://web.archive.org/web/20261219013028/https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/); sha256:6fd8e791dc8f6671b3dd27cb4a63cce39b6bbc60b5fd7e9f4db5996baefba51e)

</details>
