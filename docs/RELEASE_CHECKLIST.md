# Release checklist

## Skill quality

- [ ] `SKILL.md` has only `name` and `description` in its frontmatter.
- [ ] The skill remains one all-purpose `horse-report` skill.
- [ ] Detailed guidance lives in directly linked reference files.
- [ ] No private paths, credentials, session data, or unpublished user material are present.
- [ ] Every named source has a legitimate role and no access is overstated.

## Evaluation

- [ ] All JSON files parse.
- [ ] Every evaluation uses a real horse or a clearly defined real population.
- [ ] Historical evaluations include a cutoff date and prohibit hindsight.
- [ ] Current evaluations require retrieval dates and direct source URLs.
- [ ] At least one case covers each of BUYER, BETTOR, BREEDER, and CENSUS behavior.
- [ ] At least one case tests inaccessible or conflicting evidence.
- [ ] All 12 prompts have been run end to end against the packaged release candidate.
- [ ] Every assertion is graded in a result file that passes `python3 scripts/check_eval_results.py`.
- [ ] Any hallucination, hindsight-cutoff, identity, or citation-integrity failure has been fixed and rerun.

## Phase 2 evidence foundation

- [ ] The source registry passes `plugins/horse-report/scripts/validate_data.py`.
- [ ] Every checked-in real-horse example passes against the source registry.
- [ ] Confirmed claims have registry, official, or primary-industry evidence.
- [ ] Lead-only social evidence is not sufficient for a confirmed claim.
- [ ] Source access requirements and unresolved facts remain explicit.

## Packaging

- [ ] `python3 scripts/check_release.py` passes.
- [ ] `python3 scripts/build_release.py` creates both archives and checksums.
- [ ] Skill validation passes.
- [ ] Plugin validation passes.
- [ ] The repo marketplace resolves `./plugins/horse-report`.
- [ ] A clean checkout can be installed locally.
- [ ] The release archive contains no generated reports, caches, or credentials.
- [ ] Version numbers agree across the plugin manifest and release tag.

## Publication

- [x] Replace installation placeholders with the final GitHub owner/repository.
- [x] Add final maintainer and support details.
- [x] Confirm Apache-2.0 is the intended license.
- [x] Publish a `v0.1.0` GitHub release.
- [ ] Run fresh-task tests after installation before marketplace submission.
