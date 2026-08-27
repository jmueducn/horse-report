# Exhaustive Census Workflow

Use this workflow for requests such as:

- “Find all mares trained by Aidan O’Brien that are now in Japan.”
- “List every imported broodmare at Northern Farm from Ireland.”
- “Find all runners by a sire that changed trainers or jurisdictions.”

The objective is a defensible census, not a collection of famous examples.

## Contents

- Define the population
- Generate candidates from independent directions
- Resolve identity
- Prove each criterion separately
- Classify every candidate
- Maintain a coverage ledger
- Stopping rule
- Output schema

## Define the population

Write a one-sentence inclusion rule before searching. Specify:

- horse type, sex, or status;
- connection criterion (trainer, owner, breeder, sire, farm);
- geography and what “in” that geography means;
- time boundary (“currently,” “since 2020,” “ever”);
- whether deceased, exported onward, temporary visitors, and unnamed foals count.

For “currently in Japan,” require evidence of present or recent Japanese residence as a broodmare, racehorse, stallion, or other specified status. Temporary visitors for covering, quarantine, racing, or sale do not count unless the user says they do.

## Generate candidates from independent directions

Do not rely on one query. Build the candidate universe from both sides:

1. **Connection-first:** trainer records, stable tours, owner racing histories, Group/Grade winners, sale drafts, and race databases.
2. **Destination-first:** national import/export registers, active broodmare/stallion directories, farm rosters, sale catalogs, produce records, and local racing databases.
3. **Transaction-first:** Tattersalls, Goffs, Keeneland, Fasig-Tipton, Arqana, JRHA, mixed-sale results, and acquisition reporting.
4. **Progeny-first:** Japanese-bred foals whose imported dam may reveal a resident mare.
5. **Name-search variants:** registered name, suffix, foaling year, local-script name, aliases, and former names.

Search in English and the destination language. Record every candidate before deciding whether to include it.

## Resolve identity

Use registered name + country suffix + foaling year as the canonical key. Also record:

- sex and pedigree;
- local-script name;
- former or export name;
- registry identifier;
- trainer names and dates;
- source URLs.

Reject namesake matches when suffix, year, pedigree, or sex differs.

## Prove each criterion separately

Do not let one source stand in for all criteria.

### Connection proof

Confirm that the named trainer, owner, breeder, farm, or sire relationship actually applies to the same horse. Prefer official result records, trainer profiles, or reputable race databases.

### Location/status proof

Rank evidence from strongest to weakest:

1. Current national-stud-book ownership/location or import/export entry.
2. Current official farm roster or club record.
3. Recent locally registered foal plus explicit ownership/farm evidence.
4. Sale or trade reporting explicitly saying the horse was exported permanently.
5. Multiple consistent recent secondary sources.

The following alone are insufficient:

- a local database profile;
- a profile’s “last updated” date;
- one locally registered foal;
- a temporary covering trip;
- participation in a race or sale;
- a search snippet without the underlying page.

## Classify every candidate

Use one status:

| Status | Meaning |
|---|---|
| **Confirmed** | All inclusion criteria proved with strong evidence |
| **Probable** | Strong evidence, but one current-status field lacks registry confirmation |
| **Unresolved** | Candidate is plausible but evidence is incomplete or conflicting |
| **Excluded** | One or more inclusion criteria disproved |
| **Temporary visitor** | Entered the jurisdiction but did not establish qualifying residence |

Give an exclusion reason, such as “trained by Donnacha O’Brien, not Aidan,” “returned to Ireland after covering,” “namesake,” “deceased before broodmare residence,” or “exported onward.”

## Maintain a coverage ledger

Track:

- source class searched;
- jurisdictions and languages covered;
- year ranges;
- queries or filters used;
- pages blocked by login/paywall;
- candidate count before and after deduplication;
- unresolved candidates;
- date of research.

This ledger is the basis for any completeness claim.

## Stopping rule

Call the result exhaustive only when:

1. both connection-first and destination-first candidate generation were completed;
2. the relevant registry/import source was searched or explicitly documented as inaccessible;
3. major sale/acquisition archives were checked for the defined period;
4. every candidate has a status and evidence;
5. two successive independent search passes produce no new eligible names.

Otherwise say “best documented list found,” not “all.”

## Output schema

Create a CSV-compatible table with:

```text
canonical_name,country_suffix,foaling_year,sex,pedigree,connection,
connection_evidence,current_country,current_status,status_evidence,
classification,last_verified,notes,source_urls
```

The narrative summary must include:

- inclusion rule;
- confirmed list;
- probable/unresolved list;
- notable exclusions and temporary visitors;
- coverage ledger;
- limitations and last-verified date.

Keep the row fields tied to the inclusion test. If you add incidental details such as a recent foal's sex or sire, either cross-check them to the same standard or label them as source-specific; a peripheral conflict must not silently enter an otherwise verified census.
