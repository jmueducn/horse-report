# Contributing

Contributions that improve factual accuracy, source coverage, portability, or evaluation quality are welcome.

## Good contributions

- Add or correct an authoritative racing, sale, farm, or stud-book source.
- Improve a workflow using evidence from a real horse-report failure.
- Add a reproducible real-horse evaluation with a clear date boundary.
- Correct a factual claim, broken URL, translation, or jurisdiction-specific term.
- Reduce generic analysis or make uncertainty clearer.

## Requirements

1. Do not add credentials, session data, copied paid reports, or bulk proprietary data.
2. Link to third-party sources instead of copying their protected content.
3. Mark access requirements such as free, login, subscription, or interactive browser.
4. Keep `SKILL.md` concise; put detailed material in a directly linked reference file.
5. Use real horses in evaluations and state the research cutoff when later results could leak into the answer.
6. For Phase 2 records, give every claim at least one direct evidence URL and retrieval date; do not promote lead-only sources to confirmed facts.
7. Add new source adapters to `plugins/horse-report/data/source-registry.json` with their jurisdiction, role, authority tier, language, and permitted access path.
8. Run the validation steps in `docs/RELEASE_CHECKLIST.md` before proposing a release.

By contributing, you agree that your contribution is licensed under Apache-2.0.
