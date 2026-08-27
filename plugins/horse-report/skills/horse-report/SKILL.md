---
name: horse-report
description: Research thoroughbreds, pedigrees, sales, racing form, breeding matches, and multi-horse populations from global racing and stud-book sources. Use for a named horse; buying, betting, or breeding analysis; pedigree nicks; sale horses; Japanese racing clubs; trainer/jockey history; import/export and broodmare-residency questions; or exhaustive roster/census requests such as finding every horse matching specified connections, location, sex, or breeding criteria. Produce source-cited English/Japanese reports and portable Markdown, CSV, or Word deliverables as the task requires.
---

# Horse Research and Reports

Research individual thoroughbreds or defined horse populations. Separate verified facts from interpretation and make conclusions specific enough to guide a buyer, bettor, breeder, or researcher.

## Choose the mode

Infer the mode from the request. Do not ask the user to select a mode. If a request spans more than one goal, combine the relevant analysis naturally.

| Mode | Use for | Primary output |
|---|---|---|
| **BUYER** | Sale, hip, yearling, 2yo, horse-in-training, purchase decision | Bid range, due diligence, physical/vet flags, value |
| **BETTOR** | Upcoming race, form, fitness, pace, wagering | Back/lay/pass, value threshold, race-fit risks |
| **BREEDER** | Mare, stallion, mating, nicks, produce, stud value | Sire shortlist, evidence-backed mating recommendation |
| **CENSUS** | “All/every/list/find horses matching…”, trainer populations, imports/exports, residency, broodmare rosters | Exhaustive candidate table, inclusion/exclusion evidence, coverage statement |

Do not force a CENSUS request into a single-horse report. When the user defines the population clearly, proceed without asking them to choose one horse.

## Portable capability rules

Use capabilities available in the current environment rather than assuming product-specific tool names.

- For live research, use the available web-search, browser, HTTP-fetch, connector, or authenticated-session capability. Search and open multiple independent sources concurrently when supported.
- For interactive or login-dependent registries, use an available browser session. Never claim that a registry was searched if only a search-result snippet was inspected.
- Use parallel agents only when the environment supports them and the task benefits from independent workstreams. Parallelism is optional, not required.
- For documents, use the environment's Word/document-generation capability when available. Otherwise create clean Markdown and, for tabular census work, CSV. State the fallback plainly.
- Do not require `WebFetch`, `WebSearch`, `Bash`, `docx-js`, `python-docx`, or any other named implementation. A platform may use them, but the workflow must still work without them.
- Preserve citations as direct URLs in every portable output.

## Core workflow

1. **Confirm the subject and scope.** Start with the horse named by the user. Check country suffix, foaling year, or aliases only when needed to join records or avoid a genuine namesake conflict. Keep katakana/kanji when useful for Japanese-source research.
2. **Load only relevant references.**
   - Region/source routing: `references/us_sources.md`, `references/japan_sources.md`, `references/intl_sources.md`
   - Broodmares, registration, imports/exports: `references/studbook_sources.md`
   - BUYER/BETTOR/BREEDER theory: `references/analytical_frameworks.md`
   - Race-day or stable chatter: `references/social_sources.md`
   - Multi-horse enumeration: `references/census_workflow.md`
3. **Build evidence from primary sources first.** Prefer national stud books, racing authorities, official sale catalogs, farm/club sites, and official results. Use trade press and databases for context. Treat social posts as attributed leads, not registry proof.
4. **Cross-reference.** Confirm decisive facts from one authoritative source or two independent secondary sources. Record conflicts instead of silently choosing a convenient value.
5. **Apply mode-specific analysis.** Use two or three relevant frameworks, but report actual retrieved data rather than generic theory. If paid or inaccessible data was not retrieved, say so.
6. **Draft from `references/report_template.md`.** Write English and Japanese as independently natural sections when the task requests a bilingual report. For CENSUS mode, prioritize the evidence table and coverage statement; add Japanese only when requested or useful to the audience.
7. **Run the delivery gate.** Put a direct source URL beside every material fact or table row; a source register alone is not enough. Decision reports must state an explicit verdict and `Confidence: High / Medium / Low / Insufficient data`. In BREEDER mode, make each candidate's standing farm/country, fee season, fee, booking status, and evidence date explicit rather than leaving them implied by a link.
8. **Deliver in the requested format.** For individual reports, prefer `<HorseName>_<Mode>_<YYYY-MM-DD>.docx` when Word generation is available. For CENSUS work, provide `<Subject>_CENSUS_<YYYY-MM-DD>.csv` plus a cited Markdown or Word summary.

## Source routing

- **US:** Equibase, The Jockey Club/Equineline, BloodHorse, Brisnet, TDN, TrueNicks
- **Japan:** JAIRS Japan Stud Book, JBIS, JRA, JRA-VAN, Netkeiba, JRHA, club/farm sites, Keibabook, Nikkan Keiba
- **GB/Ireland/Europe:** Weatherbys/General Stud Book, BHA, HRI, Racing Post, At the Races, France-Galop/IFCE
- **Hong Kong/Australasia/Korea:** HKJC, Racing Australia, Australian/NZ Stud Books, KRA
- **Stallions:** official stud-farm pages, then independent trade reporting

For residence or “now in country X,” distinguish permanent import/residency from a temporary visit for covering, racing, quarantine, or sale. A foreign mare having a page in a Japanese database does not by itself prove she resides in Japan.

## Evidence and uncertainty

- Never invent a race time, rating, fee, mating, foal, owner, trainer, import status, or current location.
- Label each material assertion **Confirmed**, **Probable**, **Unresolved**, or **Excluded** when the distinction matters.
- A search-engine result, database stub, or automatically updated profile date is not proof of current status.
- A bibliography or source register does not replace adjacent citations for material claims. If several cells share one source, cite it in the row or immediately before the table and state which rows it governs.
- Explain paywalls, login barriers, 403 responses, stale records, and missing years.
- For exhaustive requests, never call the result “all” without the coverage and stopping tests in `references/census_workflow.md`.

## Analytical standard

Cut encyclopedia filler. Every major conclusion must connect horse-specific evidence.

- Prefer actual figures, produce records, comparable sales, sectionals, ratings, and named family performers over broad sire-line claims.
- State the strongest contrary interpretation and the evidence that would change the conclusion.
- Commit to a price, probability, ranking, or defined status where the evidence supports one.
- If a sentence could be copied into another horse’s report unchanged, sharpen it or remove it.

## Output quality

- Cite sources adjacent to supported claims and include a source register.
- Preserve source currencies unless conversion is requested.
- Keep registered spellings and country suffixes.
- For Word output, use professional headings and tables, set an East Asian font for Japanese text, and visually verify the rendered document when the environment supports rendering.
- Use `references/report_template.md` for mode-specific requirements.

## Reference files

- `references/us_sources.md`
- `references/japan_sources.md`
- `references/intl_sources.md`
- `references/studbook_sources.md`
- `references/social_sources.md`
- `references/analytical_frameworks.md`
- `references/census_workflow.md`
- `references/report_template.md`
