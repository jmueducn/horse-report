# Horse Report

`horse-report` is one all-purpose agent skill for source-cited thoroughbred research. It handles buying, betting, breeding, pedigrees, sales, stud books, trainer and jockey histories, and exhaustive horse-population research without requiring separate skills.

## What it does

- Researches named horses and defined populations across major racing jurisdictions.
- Uses primary racing authorities, stud books, sale companies, farms, and clubs before secondary commentary.
- Produces buyer, bettor, breeder, census, or naturally combined analysis.
- Supports English, Japanese, bilingual, Markdown, CSV, and Word-oriented deliverables.
- Separates retrieved facts from interpretation and states when decisive data could not be accessed.

The package contains instructions and source-routing knowledge. It does not bundle proprietary racing data, paid reports, credentials, or an MCP server.

## Install in Codex from this folder

Add this repository as a local marketplace, then install the plugin:

```sh
codex plugin marketplace add /absolute/path/to/horse-report-public
codex plugin add horse-report@horse-research
```

Restart the ChatGPT desktop app and begin a new task after installation.

## Install after GitHub publication

```sh
codex plugin marketplace add jmueducn/horse-report --ref main
codex plugin add horse-report@horse-research
```

Agents that support the Agent Skills folder format can instead copy `plugins/horse-report/skills/horse-report/` into their local skills directory. Exact discovery paths vary by product.

## Use

Invoke `$horse-report` explicitly or ask a matching question naturally:

- “Research Forever Young's current form and tell me the minimum odds at which he becomes a bet.”
- “Assess Almond Eye's next mating using her verified produce record and recommend four sires.”
- “Prepare a retrospective buyer report on the Tapit—Feathered colt offered at the 2019 Saratoga sale, using only information available before the sale.”
- “Find every Aidan O'Brien-trained mare now resident in Japan, as exhaustively as the evidence permits.”

## Repository layout

```text
.agents/plugins/marketplace.json       Repo marketplace catalog
plugins/horse-report/                  Installable plugin
  .codex-plugin/plugin.json            Plugin manifest
  skills/horse-report/                  The single skill
evals/evals.json                       Real-horse evaluation cases
examples/prompts.md                    Starter prompts
docs/DATA_AND_SOURCES.md               Data, access, and citation policy
docs/RELEASE_CHECKLIST.md              Public-release checklist
```

## Important limitations

- Source availability varies by jurisdiction, subscription, login state, and website policy.
- A source appearing in the reference list does not mean it was accessed in a particular report.
- Betting, purchase, and mating recommendations are research opinions, not guarantees or professional financial, veterinary, or legal advice.
- Users remain responsible for complying with source terms, licenses, and access restrictions.

## License

The original skill instructions, templates, and repository files are licensed under Apache-2.0. Third-party names, trademarks, websites, and data remain the property of their respective owners and are not relicensed by this repository.

See [PRIVACY.md](PRIVACY.md) and [TERMS.md](TERMS.md) for the public plugin policies.
