# Report Templates

Adapt the report to the language and format requested. For bilingual reports, use this top-level structure:

```
1. Header
   - Horse name (registered + katakana if applicable)
   - Country of origin, year of birth, sex, color
   - Sire / Dam / Broodmare sire
   - Report date and mode (BUYER / BETTOR / BREEDER / CENSUS)

2. English section
   - [Mode-specific sections — see below]
   - Recommendation
   - Data sources consulted

3. 日本語セクション
   - [Mode-specific sections — see below]
   - 推奨
   - 参照ソース
```

For bilingual delivery, write **English first, then Japanese**, with each section fully self-contained. Do not generate both languages automatically when the user asks for only one.

## Non-negotiable delivery checks

- Put a direct source URL beside each material fact and decision-table row. A source register may help navigation, but it does not satisfy this requirement by itself.
- End every BUYER, BETTOR, or BREEDER recommendation with two explicit labels: **Verdict:** and **Confidence: High / Medium / Low / Insufficient data**. Words such as “provisional” or “conditional” do not replace the confidence label.
- Give the research/as-of date near the title. Date changing facts such as fees, books, entries, odds, coverings, residence, fitness, and ownership.

---

## BUYER mode

### English section
- **Catalog snapshot**: hip number, consignor, sale, location, sale date
- **Pedigree**: sire's record at stud (relevant stakes winners, year-class), broodmare's race record, immediate family (siblings, second dam)
- **Physical / preview** (if available): conformation notes, walk video impressions, body weight
- **Workout / racing record** (for 2yo and HIT — horses in training): published works, race lines if any
- **Vet / health flags**: any reported issues, surgery, repository notes
- **Market context**: comparable hips' prices (last year's same sale, by same sire), expected hammer band
- **Recommendation**:
  - Bid ceiling band ("Yes up to $X; conditional $X-Y pending vet; pass above $Y")
  - Vet checks to insist on
  - In-person red flags to verify
  - Confidence level (High / Medium / Low / Insufficient data)

### 日本語セクション
- **カタログ概要**: 上場番号、生産者、セール名、開催地、セール日
- **血統**: 父の種牡馬成績、母の競走成績・繁殖成績、近親（兄弟姉妹、2代母）
- **馬体・パドック印象** (取得できれば)
- **調教・競走成績** (2歳・現役馬の場合)
- **獣医・健康面の注意点**
- **マーケット感覚**: 同セール同父系の落札相場、想定価格帯
- **推奨**:
  - 入札上限の目安（「〇〇万円までは積極的、〇〇〜〇〇万円は獣医検査次第、それ以上は見送り」）
  - 必須の獣医チェック項目
  - 現地で確認すべきポイント
  - 自信度（高 / 中 / 低 / データ不十分）

---

## BETTOR mode

### English section
- **Current form**: last 3-5 starts with finish, margin, going, distance, sectionals if available
- **Fitness signals**: recent works (date, time, ranking), gallops since last race, body weight trend
- **Race fit for next target**: distance, surface, going preference, pace shape, post position implications
- **Connections**: trainer's recent strike rate at the track / in similar races, jockey booking change if any
- **Market**: morning line / current odds, market move if observable
- **Recommendation**:
  - Confidence to back / lay / pass
  - Suggested bet types if applicable (win, place, exotic spot)
  - Confidence level (High / Medium / Low / Insufficient data)
  - Key risk: the one thing that could blow this up

### 日本語セクション
- **近走**: 直近3〜5走の着順・着差・馬場・距離・上り
- **調子の手がかり**: 直近の調教（日付・タイム・順位）、レース後のギャロップ、馬体重推移
- **次走への適性**: 距離・コース・馬場・展開・枠順
- **陣営**: 厩舎の近況、騎手乗り替わりがあれば
- **オッズ感**: 想定人気、オッズ動向
- **推奨**:
  - 買い／消し／見送りの自信度
  - 推奨買い方（単勝・複勝・馬連・三連系のどこ）
  - 自信度（高 / 中 / 低 / データ不十分）
  - 唯一のリスク（これが起きたら飛ぶ、というポイント）

---

## BREEDER mode

### English section
- **The mare**: race record, produce record (foals to date, black-type produce), commercial track record at sales
- **Pedigree analysis**: dam line strengths (speed / stamina / class), inbreeding patterns to consider or avoid
- **Nicks**: TrueNicks rating for prospective sires; broader patterns from the dam line's successful crosses
- **Sire shortlist**: 3-5 sires with rationale (physical complement, nick rating, commercial appeal, stud fee value)
- **Availability table**: one row per sire with `Rank | Sire | Standing farm and country | Fee season | Fee | Booking status | Evidence date and direct URL`. If the intended season is not published, show the latest verified season as planning context and label the future term unavailable. Never infer physical standing location solely from a fee-sheet link.
- **Recommendation**:
  - Top sire pick + reasoning
  - Alternatives by category (commercial / racing / value)
  - Structural / temperamental concerns the sire should compensate for
  - Confidence level

### 日本語セクション
- **繁殖牝馬**: 競走成績、繁殖成績（産駒数、重賞産駒）、セールでの市場性
- **血統分析**: 母系の特徴（スピード/スタミナ/底力）、避けるべき・狙うべきインブリード
- **ニックス**: 候補種牡馬とのニックス評価、母系の好相性パターン
- **種牡馬候補**: 3〜5頭の種牡馬と推奨理由（馬体補完、ニックス、市場性、種付料）
- **供用・種付条件表**: 各候補について `順位 | 種牡馬 | 供用牧場・国 | 料金年度 | 種付料 | 予約状況 | 確認日・直接URL` を明記。次年度条件が未発表なら、直近の確認済み年度を参考情報として示し、未発表と明記する。
- **推奨**:
  - 第一候補の種牡馬と理由
  - カテゴリー別の代替候補（市場性重視 / 競走重視 / コスト重視）
  - 種牡馬で補うべき構造・気性面の弱点
  - 自信度

---

## CENSUS mode

Use `references/census_workflow.md` before drafting.

### Required sections

- **Scope and inclusion rule**: define the population, geography, dates, and meaning of “currently.”
- **Confirmed matches**: one row per canonical horse identity with direct evidence for every criterion.
- **Probable / unresolved candidates**: explain exactly which proof is missing.
- **Excluded and temporary visitors**: include plausible names and the reason each does not qualify.
- **Coverage ledger**: source classes, jurisdictions, languages, years, inaccessible sources, and search date.
- **Completeness statement**: either “exhaustive under the stated scope” with stopping-rule evidence, or “best documented list found.”
- **Machine-readable deliverable**: CSV when file creation is available; otherwise a CSV-compatible Markdown table.

Recommended columns:

`Name | Suffix | Foaled | Pedigree | Connection proof | Current-status proof | Classification | Last verified | Sources`

Do not repeat the complete table in two languages unless requested. For bilingual delivery, translate the executive summary, scope, exclusions, and limitations; preserve canonical names and source URLs.

---

## Required in BUYER, BETTOR, and BREEDER: "What would change this call"

Every report ends with a short section (3-5 sentences max) titled **"What would change this call"** (Japanese: **「判断が変わるのはどの場合か」**). It must name the *specific* data point, race result, or scenario that would flip the recommendation — not a generic risk. Examples:

- BUYER: "If the dam's listed Drefong 3yo filly fails to break maiden in her next two starts, downgrade this hip from Buy to Pass — that's the produce-record collapse the price doesn't account for."
- BETTOR: "If the morning-line drifts below 6/5 by 30 minutes before post, switch from BACK to PASS — value disappears at that price."
- BREEDER: "If the 2024 Kitasan Black colt is withdrawn from the Select Sale catalog, that's the produce-record signal that overrides any nicks theory — switch to Drefong return mating."

If you cannot name a specific scenario that would flip the call, the recommendation is over-confident — go back and add one.

## BREEDER-specific: required data, not theory

The BREEDER section, in particular, is the easiest mode to fail by producing sire-line theory ("Sunday Silence × Mr. Prospector works") instead of mare-specific data. Before writing recommendations, the report MUST attempt to surface:

- **TrueNicks rating for each candidate sire × this mare** (the actual letter grade with sample size). If the rating cannot be fetched, label it as "not retrieved" — do not write a nicks paragraph without it.
- **Sibling produce records** — what have her half-siblings (out of the same dam) produced? Their racing form? This is the closest signal to what her own foals will look like.
- **Specific foals already on the ground** — for each of her existing produce, what is the current report? Have any been catalogued for sale? Have any debuted? A 3yo with a maiden win is the single best price-justification signal and trumps any pedigree theory.
- **Dam-line stakes producers in the last two generations** — names, not abstract "strong family" claims.
- **Female-family classification** — the Bruce Lowe family number and any Reines-de-Course / blue-hen status (see `references/studbook_sources.md`). Name the specific blue-hen branch (e.g. "9-c, tracing to La Troienne") rather than saying "strong family."

Use the registries in `references/studbook_sources.md` (Weatherbys GSB, Equineline, JBIS, Australian Stud Book, France-Galop SIRE, pedigreequery.com) to source the mare's produce record and family classification — these are registry-grade, unlike a casual web summary.

If three of the four above are missing or "not retrieved", the BREEDER analysis is being written on too little real data — say so explicitly in the report and downgrade confidence accordingly.

## Tone reminders

- Recommendations should commit. "Conditional buy to $400k" beats "this is a nice colt".
- Uncertainty is OK — say "data is insufficient" rather than hedge with weasel words.
- Don't pad. A short, sharp report is more useful than a long vague one.
- If a paragraph would read identically in a report about a different horse, cut or rewrite it.
