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
- [ ] Confirm Apache-2.0 is the intended license.
- [ ] Publish a `v0.1.0` GitHub release.
- [ ] Run fresh-task tests after installation before marketplace submission.
