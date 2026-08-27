# Phase 2 data layer

Phase 2 adds structured, source-traceable live data underneath the existing `horse-report` skill. It does not split BUYER, BETTOR, BREEDER, or CENSUS into separate skills.

This boundary follows OpenAI's current plugin guidance: [skills carry repeatable workflows and decision rules](https://developers.openai.com/plugins/build/skills), while an [MCP server supplies live data, authentication, and controlled tools](https://developers.openai.com/plugins/build/mcp-server).

## Current foundation

- `plugins/horse-report/schemas/horse-record.schema.json` defines one light horse record made of claims and evidence.
- `plugins/horse-report/data/source-registry.json` defines the first dated Japanese-source routing set.
- `plugins/horse-report/scripts/validate_data.py` checks identifiers, dates, direct URLs, claim-to-evidence links, and the evidence level behind confirmed claims.
- `plugins/horse-report/examples/almond-eye.record.json` is the first real registry-backed example, limited to the evidence actually retrieved.

The subject block intentionally stays small: name is required; country suffix, foaling year, and aliases are optional safeguards when records conflict.

## Evidence contract

Every extracted claim must contain:

1. A domain and field, such as `produce / 2024_foal` or `residence / current_farm`.
2. A value and status: confirmed, probable, reported, inferred, unresolved, excluded, or temporary.
3. At least one evidence ID.

Every evidence item must contain:

1. The source-registry ID.
2. The direct page URL actually used.
3. The retrieval date.
4. The source type and access status.

`confirmed` claims must have registry, official, or primary-industry evidence that was actually opened or supplied by the user when the source registry is supplied to the validator. Merely listing an authoritative but unavailable page does not qualify. X posts remain attributed leads or supporting evidence; they do not prove registration, official entry, or permanent residence by themselves.

## Japanese-first source order

1. JAIRS Japan Stud Book for registry identity, produce, covering, and import/export records.
2. JRA and its international site for entries, results, racing status, workouts, ratings, and race-day data; NAR for local-government racing.
3. JRHA for official sale catalogs and results.
4. JBIS for pedigree, produce, racing, and sale cross-checks.
5. JBBA Uma Furusato and named official farms, clubs, owners, and stables for residence, retirement, mating, fee, or fitness statements.
6. Netkeiba for discovery, context, and cross-checking.
7. Attributed X posts as leads or time-sensitive supporting evidence.

## Validate records

```sh
python3 plugins/horse-report/scripts/validate_data.py \
  plugins/horse-report/data/source-registry.json
python3 plugins/horse-report/scripts/validate_data.py path/to/horse-record.json \
  --sources plugins/horse-report/data/source-registry.json
```

The validator is dependency-free. The JSON Schemas are also provided for editors and other implementations that support JSON Schema 2020-12.

## Next implementation slice

The first live lookup should accept a mare's name and return pedigree, produce, covering, residence, sale, and current-status claims in this record format. Start with JAIRS/JBIS and named official farm or club pages. After the source adapters work end to end, expose them as narrowly scoped read-only MCP tools for ChatGPT and Codex.

Planned tool boundary:

- `lookup_horse_record` — one named horse, selected domains, direct evidence.
- `find_horses` — a defined population with inclusion, exclusion, and coverage records.

The skill remains responsible for source routing, cross-checking, analytical frameworks, decisions, and report presentation. The data tools are responsible only for live retrieval and normalized evidence.

## Adapter backlog

| Source | First fields | Expected access path | Status |
|---|---|---|---|
| JAIRS Japan Stud Book | identity, pedigree, produce, covering, import/export | Interactive or authenticated browser; do not treat a menu or search snippet as a record | Contract proven with the Almond Eye example; automated adapter not started |
| JBIS | horse profile, broodmare produce, pedigree, race and sale links | Public page fetch with browser fallback | Reconciliation source proven; automated adapter not started |
| JRA / JRA international | entries, results, status, workouts, weights, ratings | Public pages and official files | Source registered; automated adapter not started |
| NAR | local entries, results, status and connections | Public pages | Source registered; automated adapter not started |
| JRHA | catalog identity, hip, consignor, sale result and JPY | Public HTML/PDF | Source registered; automated adapter not started |
| Netkeiba | discovery, covering dates, news and cross-checks | Public or authorized browser depending on page | Secondary-source route registered; automated adapter not started |
| JBBA Uma Furusato | named-horse and farm-level residence, retirement, farm directory | Public pages | Source contract proven during Loves Only You evaluation; automated adapter not started |
| Named farms and clubs | residence, retirement, mating, fee, fitness | Public pages or the user's authorized session | Northern Farm, DMM BANUSY, Carrot, Silk, Shadai and Sunday routes registered; adapters not started |
| X | attributed announcements and leads | Direct post in a permitted browser session | Lead-only source; not allowed to confirm registry, entry or residence alone |
