# Japan Sources

## JAIRS Japan Stud Book (studbook.jp)

The Japanese Stud Book is the registry authority for identity, registered produce, covering returns, import/export movements, and recorded changes such as death or removal from stud.

**Start pages:** `https://www.studbook.jp/users/en/UserMenu` (English) and `https://www.studbook.jp/users/ja/UserMenu` (Japanese). Search interactively when direct fetching fails, then preserve the resolved horse-record URL rather than citing the menu or a search snippet.

**Best for:**
- Registered identity, pedigree, sex, color, and foaling date
- Broodmare produce and covering returns
- Keeper/farm fields as recorded for a covering or foaling year
- Import, export, death, and put-out-of-stud events

**Watch out for:**
- An open record is not real-time physical tracking. Pair it with recent breeding activity or a current farm/club statement when present residence matters.
- Distinguish registered produce from provisional or Return-of-Mare entries using the site's notation guide.
- The English display can compress Japanese owner, keeper, producing-farm, and locality fields. Check the Japanese labels when those distinctions affect the answer.

## Netkeiba (netkeiba.com / db.netkeiba.com)

The de facto database for Japanese racing. Free tier covers nearly everything needed for a report.

**Search URL pattern:**
`https://db.netkeiba.com/?pid=horse_search&word=<URL-encoded katakana name>`
Then resolve to the horse's profile: `https://db.netkeiba.com/horse/<8-digit-id>/`

**Best for:**
- Full race record (着順 finish position, 馬場 going, time, 上り last 3F)
- Pedigree (5代血統表 5-generation pedigree)
- Workout records (調教タイム)
- Owner / trainer / breeder
- Popular consensus comments (掲示板, sometimes useful sentiment)

**Watch out for:**
- Horse names must be in **katakana** for accurate matches. If the user gives romaji, convert mentally (e.g., "Equinox" → エクイノックス).
- Country-suffix horses (foreign-bred JRA runners) are listed by their JRA-registered katakana name, not the original English name.

## JBIS (jbis.or.jp)

Japan Bloodstock Information System, operated by the Japan Bloodhorse Breeders' Association. Use JAIRS Japan Stud Book as the registry authority and JBIS as a major pedigree, breeding, and racing information source.

**Finding the right URL:** Search `site:jbis.or.jp <registered name or katakana name>` and open the resolved profile before following its pedigree, broodmare, race, or sale tabs. Do not guess an ID or treat a search snippet as the record.

**Best for:**
- Pedigree, breeding, race, and sale cross-checks
- Broodmare sire / female-family branch
- Sale price at JRHA Select Sale, foal share / club shares if applicable
- Sibling list with race records
- Produce record (繁殖牝馬情報) for retired mares

**Watch out for:**
- Prefer JBIS over crowd-edited summaries for pedigree and breeder information, but defer to JAIRS Japan Stud Book for registry facts.
- If a broodmare page will not load, use JAIRS as the controlling registry source and another direct primary or industry source as the cross-check. Do not replace missing registry evidence with a crowd-edited produce table.

## JBBA Uma Furusato (uma-furusato.com)

The Japan Bloodhorse Breeders' Association's named-horse and farm directory can provide a current farm-level residence signal, retirement context, and a linked farm address.

**Best for:**
- Named retired horses and stallions
- Farm-level standing location and farm directory details
- A current cross-check when JAIRS records breeding activity but not a precise present address

**Watch out for:**
- State the precision actually shown: farm-level evidence is not a same-day barn, paddock, or GPS confirmation.
- Cite both the named-horse page and linked farm page when the location conclusion relies on both.

## JRHA (jrha.or.jp)

Japan Racehorse Association — runs the Select Sale (the major Japanese yearling/foal auction).

**For sale catalogs:**
- Select Sale yearling/foal catalog pages list hip, consignor, pedigree summary, video link.
- After the sale, results pages give hammer prices.

**Best for (BUYER mode):**
- Catalog page details that wouldn't be in Netkeiba
- Post-sale price benchmarks for similar pedigrees in the same year

## Japanese horse clubs

Club-owned horses (a major share of JRA runners) get detailed update posts from their clubs. These are gold for current condition.

| Club | URL | Notes |
|---|---|---|
| Sunday Thoroughbred Club (サンデーサラブレッドクラブ) | `https://www.sundaytc.co.jp/` | Public club and recruitment pages; member updates require authorization |
| Carrot Club (キャロットクラブ) | `https://carrotclub.net/` | Public club news,募集 records, and broodmare/foal features |
| Silk Horse Club (シルク・ホースクラブ) | `https://www.silkhorseclub.jp/` | Public club, recruitment, and feature pages |
| DMM BANUSY | `https://banusy.dmm.com/` | Public horse/recruitment pages and first-party updates |
| Tokyo Thoroughbred Club (東京サラブレッドクラブ) | `https://www.tokyo-tc.com/` | Public recruitment and news pages; some content is member-only |
| G1 Thoroughbred Club | `https://www.g1tc.co.jp/` | Public club and recruitment pages |
| Lord Horse Club (ロードホースクラブ) | `https://lord-to.co.jp/` | Public club and recruitment pages |

**Best for:**
- Trainer comments after recent works
- Body weight trend
- Stable/farm location and turnout schedule
- Target race plans (next entry)

**Watch out for:**
- Most club sites require member login for the latest updates. Public-facing news posts are usually available without login.
- Tone is promotional — discount glowing language but trust factual data (weights, work times, locations).
- Cite a direct public horse or announcement page, not merely the club homepage. Do not republish member-only text or expose authenticated URLs/session data.

## JRA official (jra.go.jp)

The Japan Racing Association's own site — the authoritative source for JRA-registered horses, official race results, and the official racecard.

**Key sub-paths:**
- Horse search: `https://www.jra.go.jp/JRADB/accessU.html?CNAME=pw01dud<10-digit horse ID>/D4`
- Race results by date: `https://www.jra.go.jp/keiba/thisweek/` and back-archive pages
- Racing calendar / weekly card: `https://www.jra.go.jp/keiba/calendar/`
- Stakes nominations and entries: pages under `https://www.jra.go.jp/keiba/overseas/` for international targets

**Best for:**
- The official, undisputed record for a JRA horse — including registry status (active / retired / 抹消)
- Racecard for the current week's JRA meetings (Saturday/Sunday entries)
- Stakes program structure, conditions, weights
- International runner news (JRA's own communications on horses heading abroad)

**Watch out for:**
- The site's Japanese pages are deeper and more current than the English-language pages — for a Japan-domiciled horse, search the Japanese path first.
- The horse-detail URL uses a 10-digit ID, not a name — find the ID first via Netkeiba or a Google search before constructing the JRA URL.
- Layouts change frequently around big race weekends; if a URL 404s, try the parent index page and follow links.

## JRA-VAN (jra-van.jp / nk.jra-van.jp)

A JRA-affiliated paid data service. Most useful data is behind login, but several public-facing pages are very useful and not paywalled.

**Public-facing endpoints worth knowing:**
- Stallion profiles & progeny earnings tables: `https://nk.jra-van.jp/sire/...`
- Horse data search: `https://nk.jra-van.jp/horse/...`
- Race results & analysis columns (selected articles open): `https://www.jra-van.jp/race/...`
- Weekly outlook columns by named JRA-VAN handicappers (some open): `https://www.jra-van.jp/fun/...`

**Best for:**
- Stallion progeny earnings tables (current-year and lifetime) — invaluable for BREEDER mode when comparing candidate sires by actual production, not theory
- Named-handicapper race previews — better-attributed than aggregator sites
- JRA-VAN's data tools (when accessible) include sectional times and lap analysis that Netkeiba's free tier doesn't expose

**Watch out for:**
- Anything behind the JRA-VAN ATARO / WIN5 paywall will return a login page. Don't try to scrape it — surface what's free and label the rest as "JRA-VAN paid data not consulted in this session."
- For deep training-time analysis, JRA-VAN's open columns often quote a named JRA-VAN analyst — attribute the quote rather than restating it as fact.

## Nikkan Keiba (日刊競馬 / nikkan-keiba.com)

A horse-racing newspaper (the Japanese equivalent of the Racing Post or Daily Racing Form).

**Best for:**
- Paddock notes (パドック評)
- Pre-race training analysis from named press handicappers
- Long-form columns on the Classic-trail 3yos and top campaigners

**Watch out for:**
- Some content is paywalled / print-only. Use what's web-accessible; do not pretend to have read articles you couldn't fetch.

## Keibabook (競馬ブック / p.keibabook.co.jp)

The most respected Japanese racing trade paper, especially for training analysis. The professional handicappers' standard.

**Best for:**
- 調教評価 (workout grades) — Keibabook's CW/坂路 workout ratings and short comments are the gold standard; the 本紙 (main-paper) mark carries weight
- 厩舎の話 (stable quotes) — direct, attributed trainer comments
- パドック・返し馬評 (paddock & warm-up notes)
- Long-form analysis of Classic-trail and top-campaign horses

**Watch out for:**
- Most depth is behind the paid 競馬ブックWeb subscription. Surface the free headline marks; label paid content as not consulted. Attribute any comment to "Keibabook" by date.

## Weekly Gallop (週刊Gallop / news.sp.gallop.jp)

A weekly racing newspaper from Sankei. Strong on POG (Paper Owner Game) prospect coverage and feature interviews.

**Best for:**
- 2yo / first-crop prospect profiles (POG angle — valuable for BUYER mode on young horses)
- Feature interviews with trainers/jockeys
- Weekly big-race previews

## Yahoo! Keiba (keiba.yahoo.co.jp) & sp.netkeiba

Aggregators that surface JRA data plus user/consensus sentiment.

**Best for:**
- Quick consensus/popularity read (予想印 marks aggregated)
- A fast cross-check of the data already pulled from Netkeiba/JRA
- Free and rarely paywalled — a good fallback when JBIS or Keibabook won't load

**Watch out for:**
- Consensus marks are sentiment, not analysis. Use as a sanity check on your own read, not as a source of fact.

## Practical tips

- Always include the **katakana name** in the Japanese section of the report, even if the English section uses the romanized form.
- Currency for JRHA and club horses is **JPY**. A yearling at ¥500m is ~$3.3m USD — don't accidentally drop a zero.
- For Japanese horses, **father / mother / mother's father** (父・母・母父) is the standard short pedigree string; use it in the Japanese section.
