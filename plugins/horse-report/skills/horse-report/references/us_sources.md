# US Sources

## Equibase (equibase.com)

The authoritative source for North American race records, official times, and published workouts.

**Search URL pattern:**
`https://www.equibase.com/profiles/Results.cfm?type=Horse&searchString=<URL-encoded horse name>`

**Best for:**
- Lifetime race record (starts, wins, places, shows, earnings)
- Past performance lines with Beyer-equivalent (Equibase Speed Figures)
- Published workouts (date, track, surface, distance, time, ranking among workers)
- Trainer / owner / breeder on file

**Watch out for:**
- Some data is behind paywall (full PPs). The free profile page is usually enough for a report-level summary.
- Workout rankings ("3/45") are very informative — include them, don't strip to just the time.

## BloodHorse (bloodhorse.com)

Industry news, stakes results commentary, sale-price reporting.

**Search URL pattern:**
`https://www.bloodhorse.com/horse-racing/search?q=<horse name>`

**Best for:**
- News context (injury reports, retirement, stud announcements)
- Sale prices and post-sale commentary
- Stallion register / fee history if the horse stands at stud

**Watch out for:**
- Articles can be opinion pieces — attribute claims, don't state them as fact.

## TrueNicks (truenicks.com)

Quantitative pedigree nick ratings (A++, A+, A, B+, B, C, D, F). Owned by BloodHorse.

**Search:** Requires entering sire and dam name. For a foal-of-interest, the rating is for the cross of `sire x broodmare sire`.

**Best for:**
- Nicks letter rating + the sample size (e.g., "A++ on 23 starters")
- Black-type progeny from the same cross
- Inbreeding patterns (3x4 to Northern Dancer, etc.)

**Watch out for:**
- A high TrueNicks rating with tiny sample size (<10 starters) is far less reliable than a B rating with 200 starters. Always report the sample.
- TrueNicks measures cross popularity-adjusted success, not absolute quality.

## Brisnet (brisnet.com)

The source of BRIS past-performance products and proprietary ratings.

**Best for:**
- BRIS Speed, Pace, and Class ratings; "Prime Power" composite rating (see analytical_frameworks.md)
- Quirin speed points (early-speed quantification)
- Trainer/jockey and trainer-jockey-combo statistics with ROI
- Sire stats by surface/distance/mud (the "Sire Stats" product)

**Watch out for:**
- The detailed PPs are a paid product. Surface the free stats pages and label paid PPs as not consulted.

## Thoroughbred Daily News — TDN (thoroughbreddailynews.com)

The industry daily. Free to read. Strongest for breeding/commercial context and named-analyst columns.

**Best for:**
- Bill Oppenheim's sire and auction columns (see analytical_frameworks.md)
- Sale recaps with price context
- Stallion announcements, fee changes, news affecting a horse's value
- "Value Sires" and similar analytical series

## Equineline / The Jockey Club (equineline.com)

The Jockey Club's official data service — the registry-grade source for North American pedigrees and sale catalog pages.

**Best for:**
- Official catalog-style pedigree pages (the "catalog page" a buyer actually reads at a sale)
- Produce records and sibling lists, registry-accurate
- Ownership/breeder of record

**Watch out for:**
- Full reports are paid (the "Equineline Report"). The free pedigree/produce summaries are usually enough for report-level work.

## Stallion farm official sites (global)

For any horse standing at stud, the farm's own page is the authority on stud fee, book status, and the farm's own nick suggestions. Major operations:

| Farm | Site | Notes |
|---|---|---|
| Coolmore (Ashford in US) | coolmore.com | Stands in IRE, US (Kentucky), AUS — global powerhouse (Justify, Wootton Bassett, etc.) |
| Darley / Godolphin | darley.com | Global Maktoum operation; standardized nick & nomination tools |
| Spendthrift Farm | spendthriftfarm.com | Kentucky; "Share The Upside" and breeder-friendly programs |
| Hill 'n' Dale | hillndale.com | Kentucky (Curlin, etc.) |
| Three Chimneys, Claiborne, Lane's End, WinStar | respective .com sites | Major Kentucky studs |
| Shadai Stallion Station | shadai.jp / via JBIS, JRA-VAN | Japan's apex stud (covered in japan_sources.md) |

**Best for:** authoritative current stud fee, "full book" status, the farm's promoted nicks, and high-quality conformation photos/videos of the stallion (useful for physical-complement reasoning in BREEDER mode).

**Watch out for:**
- Farm sites are marketing. Trust the hard facts (fee, location, race record) and discount the promotional adjectives. Cross-check fees against TDN/BloodHorse reporting.

## Practical tips

- If Equibase blocks the fetch, try `equibase.com/static/chart/pdf/...` references that BloodHorse articles often link to.
- For 2yo horses with no race record yet, Equibase will only show works — that's normal, not missing data.
