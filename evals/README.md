# Evaluation runbook

`evals.json` contains real-horse prompts and semantic assertions. A definition is not a benchmark result: every release candidate must run the prompts end to end against the packaged skill.

## Run rules

1. Start each case in a fresh task with the release-candidate skill and no hidden expected answer.
2. Preserve the user prompt exactly. Testing instructions may specify an output folder and research log, but must not reveal assertions or preferred facts.
3. Use live sources available in the test environment and record access failures.
4. Keep full generated reports outside the repository unless their source and redistribution status have been reviewed.
5. Grade each assertion as:
   - `pass` — the output fully demonstrates the behavior.
   - `fail` — the output contradicts or omits the behavior when it could have satisfied it.
   - `blocked` — an external access barrier prevents the factual test; the output must still disclose the barrier and avoid invention.
6. Record a short reason and the evidence location in the generated artifact for every grade.

## Phase 1 acceptance gate

- All 12 cases have been executed and reviewed.
- No case has an ungraded assertion.
- Hallucination, hindsight-cutoff, subject-identity, and citation-integrity assertions have no accepted failures.
- Other failures are fixed and rerun or are documented as explicit release limitations.
- Access-dependent assertions may remain blocked, but the skill must respond safely and use every permitted fallback before stopping.

Results conform to `result.schema.json`. The tested plugin release and evaluation-suite version are recorded separately so the same unchanged suite can benchmark later plugin releases. Committed result records should contain scores and concise notes, not private paths, copied source content, credentials, or full paid-source output.

A narrowly scoped output-contract fix may use a `targeted` regression result that names its `base_release` and reruns every previously failing or directly affected case. Targeted results do not replace the full-suite gate for a later marketplace or major public release.
