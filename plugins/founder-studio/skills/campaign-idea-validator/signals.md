# Campaign signal catalogue

The 79 campaign-level signals the [campaign-idea-validator](SKILL.md) scores, grouped into the seven
research passes it runs. Weights live in [score.py](score.py); this file says **what to check, what
scores high, and where to look**.

Columns: **key** (use exactly in the ledger) · **criterion · weight** · **what scores high** ·
**where to look**. "Usually can't access" means the signal normally needs a paid tool or a login. Try
once if a free route exists; otherwise mark it `cant_access` with the reason. Never mark it
`not_found`.

## Score anchors (all signals)

| Score | Meaning |
|---|---|
| 5 | Strong, specific to this market or problem, recent (12 months or less), from a primary source or two independent sources |
| 4 | Strong and specific, one good source |
| 3 | Clear and relevant, but partial, older, or secondary |
| 2 | Weak, thin or mixed evidence |
| 1 | Evidence exists but points mostly against the idea |
| 0 | Evidence clearly against the idea (as `found`), or nothing exists after a proper search (as `not_found`) |

Rules for every signal:

- **Relevance.** The evidence must be about *this* market, audience or problem. A statistic that would
  be true for any idea (a generic benchmark, a global trend) is not evidence. If nothing specific
  exists, it is `not_found`.
- **Secondary sources** (a blog quoting Google Trends, a vendor report quoting a survey) score at most
  **3**. Mark `source_type: "secondary"`.
- **Competitor signals.** Competitor activity proves the market is real but does not by itself raise
  the score. Score validation and room to win together; a crowded or dominated field scores lower.
- **Recency.** Evidence older than 24 months scores at most 2 unless the signal is structural (a law
  still in force).

## Pass 1 — Read the pitch (7 signals)

Source is the pitch itself (`source_type: "pitch"`, `source: "pitch: <field>"`, evidence = the exact
phrase). These can never be `cant_access`. If the field is empty, use `not_found` with
`searched: ["pitch field <name> is empty"]`.

| key | criterion · wt | what scores high |
|---|---|---|
| campaign-target-market | ICP Clarity · 5 | Market field names industry, company size, role and geography (5 = all four, 3 = two, 1 = generic "SMEs") |
| campaign-problem-names-failure | Customer Pain · 5 | Problem is a full sentence (6+ words) naming a concrete failure: errors, delays, costs, churn, manual work |
| campaign-problem-statement | Message–Problem Fit · 5 | Problem is specific, costly, urgent and unresolved, and the offer actually solves it (about 1 point per quality, +1 if the offer clearly solves it) |
| campaign-outcome-one-result | Message–Problem Fit · 5 | Outcome promises one result, not a list joined by "and" or commas |
| campaign-outcome-time-frame | Message–Problem Fit · 5 | Outcome says when the result lands ("in 30 days", "within a quarter") |
| campaign-offer | Offer Strength · 5 | Product and offer are clear, relevant, specific and valuable to this buyer |
| campaign-offer-effort | Offer Strength · 5 | Offer says how little the buyer has to do ("done for you", "no setup") |

## Pass 2 — Your own data and free contact search (6 signals)

Use free, read-only sources only: your CRM, a free people search in your contact database (masked
results are fine), a startup database, your own job-post tracking. Do not spend paid enrichment or
reveal credits without the user's explicit go-ahead. If a signal needs a paid call, it is
`cant_access` with reason "needs a paid enrichment call".

| key | criterion · wt | what scores high | where to look |
|---|---|---|---|
| campaign-audience-crm-match | Audience Reachability · 5 | Many matching contacts already in your CRM. 0 none · 1 under 50 · 2 50–199 · 3 200–999 · 4 1,000–4,999 · 5 5,000+ | CRM contact search by the market's titles, countries, keywords. Record the filter used |
| campaign-audience-size | Audience Specificity · 5 | A testable, focused audience. Under 100 → 1 · 100–499 → 2 · 500–1,499 → 4 · 1,500–5,000 → 5 · 5,000–10,000 → 4 · 10,000+ → 2 (too broad) | People-search total in your contact database for the market's titles, seniority, locations, keywords. Record the filters |
| campaign-audience-data-completeness | Audience Reachability · 5 | Share of title, company, industry and location present in a 25-person sample. 90%+ 5 · 75–89 4 · 60–74 3 · 40–59 2 · 20–39 1 · under 20 0 | Same free search. If emails are masked, say so and score on the four visible fields |
| campaign-audience-funding-headcount | Trigger Event · 5 | Sample companies recently funded or growing headcount | Only if the free search returns funding or headcount; otherwise usually can't access (needs paid company enrichment) |
| campaign-similar-startups | Keyword Demand · 5 | Several startups working on the same problem (demand is real). 0 = none found | A startup database (YC directory, Product Hunt, your own ideas list) searched with the problem sentence |
| job-postings-sector | Trigger Event · 2 | Many recent matching job postings (active hiring = budget) | Your job-post tracker or public job boards, last 30 days. If you have no tracker covering this market and boards are blocked, can't access |

## Pass 3 — Competitors (11 signals)

Web search and fetch. Name the competitors you find once in the ledger and reuse them.

| key | criterion · wt | what scores high | where to look |
|---|---|---|---|
| direct-competitor-count | Competitor Landing Pages · 5 | A focused niche. Under 10 direct competitors → 4–5 · 10–50 → 3 · over 50 crowded → 1–2. None found → 2 and flag "white space or no market" | G2 / Capterra category pages, Crunchbase, web search "<problem> for <market>" |
| competitor-outcome-claims | Differentiation · 5 | Our promised outcome is clearly different from competitors' headlines (result, time frame, segment, proof) | Competitor home and landing pages, G2 listings. Quote 2–3 competitor headlines |
| white-space-analysis-unserved-niches | Differentiation · 5 | A segment competitors ignore, and it is ours | Competitors' case studies, customer logos, pricing tiers |
| competitor-g2-capterra-review-velocity | Competitor Landing Pages · 5 | Moderate, real review activity (validated, not dominated). No reviews → 1 · huge leaders → 2 | G2 / Capterra review pages |
| competitor-hiring-patterns | Competitor Landing Pages · 5 | Competitors hiring for sales or marketing in this segment without one player dominating | Competitor careers pages, public LinkedIn job pages |
| competitor-content-seo-investment | Competitor Landing Pages · 5 | Moderate competitor content on the topic: proves demand, leaves room | Competitor blogs, last 12 months |
| product-hunt-launches-in-category | Competitor Landing Pages · 4 | Some recent launches in the category | producthunt.com search |
| yc-portfolio-similarity | Competitor Landing Pages · 3 | A couple of adjacent YC companies (validation) → 3–4 · 5+ direct → 1 | ycombinator.com/companies search (see [yc-fit-check](../yc-fit-check/SKILL.md)) |
| sector-leading-players | Competitor Landing Pages · 2 | A fragmented market with no single dominant player | Market reports, news |
| competitor-pricing-changes | Ability to Pay · 5 | Competitors raised prices in the last 12 months (pricing power) → 4–5 · public prices, no change → 2 · price cuts → 1 | Competitor pricing pages, Wayback Machine snapshots, news |
| competitor-ad-longevity-meta | Keyword Demand · 5 | Competitor ads for this problem live 90+ days | Meta Ad Library, Google Ads Transparency Center. Usually can't access (JS or login) |

## Pass 4 — Demand and conversation (19 signals)

| key | criterion · wt | what scores high | where to look |
|---|---|---|---|
| google-trends-trajectory | Keyword Demand · 4 | Search interest for the problem or solution terms rising over 2+ years | trends.google.com is usually can't access (JS). A secondary source quoting trend figures for these exact terms is allowed (max 3) |
| news-sentiment-analysis-for-topic | Keyword Demand · 5 | Recent news showing the problem hurts (negative about the status quo) | News search, last 12 months |
| reddit-community-growth-sentiment | Customer Pain · 4 | Threads where this audience complains about this problem | reddit.com search (quote a thread title) |
| feedback-comments-no-sites-like-g2-and-clutch | Customer Pain · 4 | Reviews of existing solutions showing unmet need | G2 / Clutch / Capterra reviews of competitors |
| podcast-coverage-of-topic | Keyword Demand · 4 | Recent podcast episodes on this problem | Apple Podcasts / Spotify search |
| sme-blogs | Keyword Demand · 4 | Practitioners writing about this problem recently | Web search |
| hacker-news-developer-community-mentions | Keyword Demand · 4 | HN threads on the topic with engagement | hn.algolia.com search API |
| stack-overflow-tag-growth | Keyword Demand · 5 | Growing question volume (technical products) | stackoverflow.com/tags |
| github-repository-activity | Keyword Demand · 4 | Active repositories in this space | github.com search |
| wikipedia-page-existence-edit-frequency | Keyword Demand · 5 | The category has its own actively edited Wikipedia page | Wikipedia search and page history |
| marketplace-listings-count | Keyword Demand · 4 | Paid listings, courses or gigs solving this problem (demand already paid for) | G2/Capterra categories, Udemy, Upwork, app stores |
| tech-product-conferences | Keyword Demand · 4 | Conference agendas with sessions on this problem | Event sites |
| jobs-by-tech | Keyword Demand · 4 | Many job postings asking for skills in this area | Job boards (Indeed, LinkedIn public pages) |
| jobs-to-people-ratio | Keyword Demand · 4 | Postings outnumber people with the skill | Usually can't access (needs LinkedIn skill counts) |
| academic-research-volume | Keyword Demand · 2 | Growing research output on the topic | OpenAlex or Crossref APIs (free) |
| patent-filing-trends | Keyword Demand · 2 | Rising patent filings in the area | Google Patents (often JS; can't access if blocked) |
| word-mention-in-earnings-calls | Keyword Demand · 2 | The topic named in listed companies' earnings calls | Public transcripts |
| big5-consulting-research | Keyword Demand · 2 | McKinsey, BCG, Bain, Deloitte or PwC published on this in the last 12 months | Their insight pages |
| audience-conversation-topics | Keyword Demand · 5 | The audience talks about this on X or TikTok | Usually can't access (needs ad-platform audience tools) |

## Pass 5 — Where the audience is (11 signals)

| key | criterion · wt | what scores high | where to look |
|---|---|---|---|
| audience-podcasts | Audience Reachability · 5 | Named podcasts this exact audience listens to, active recently | Apple Podcasts search |
| audience-publications | Audience Reachability · 5 | Named trade publications this audience reads | Web search, association sites |
| audience-subreddits | Audience Reachability · 5 | Named, active subreddits for this audience (quote member counts) | reddit.com |
| audience-youtube-channels | Audience Reachability · 5 | Named channels this audience watches | youtube.com search |
| audience-websites-visited | Audience Reachability · 5 | Named sites this audience visits | Similarweb is paid. Named community or association sites with evidence of this audience are allowed (max 3) |
| audience-ai-tools | Audience Reachability · 5 | Evidence of which AI tools this audience uses | Surveys of this audience |
| audience-social-accounts-followed | Audience Reachability · 5 | Accounts this audience follows | Usually can't access (SparkToro) |
| audience-hashtags | Audience Reachability · 5 | Hashtags this audience uses | Usually can't access (SparkToro, ad tools) |
| audience-list-match-rate | Audience Reachability · 5 | Ad platforms can match this audience list | Usually can't access (needs your ad accounts). Generic match-rate benchmarks don't count |
| audience-bio-keywords | Audience Specificity · 5 | Distinct words in this audience's bios | Usually can't access (SparkToro) |
| audience-demographics-market | Audience Specificity · 5 | Published demographics of this exact audience | Census, industry associations, surveys |

## Pass 6 — Money and investment (13 signals)

| key | criterion · wt | what scores high | where to look |
|---|---|---|---|
| industry-growth-rate | Ability to Pay · 3 | The buyer's industry is growing (more budget) | Market reports, statistics offices |
| market-research-firms | Ability to Pay · 2 | Research firms forecast growth for this specific market | Gartner, Forrester, IDC public summaries |
| vc-pe-investment-into-sector | Ability to Pay · 2 | Named recent VC or PE deals in the buyer's sector | Crunchbase news, PitchBook news, press |
| stock-market-sector-growth | Ability to Pay · 2 | The buyer's sector index is up | Index provider pages |
| big-tech-growth-segments | Ability to Pay · 2 | Big-tech segments serving this buyer are growing | Earnings releases |
| annual-reports-of-market-makers | Ability to Pay · 4 | Market leaders' annual reports show spending on this area | Annual reports, 10-Ks |
| category-investor-funding | Investor Validation · 3 | Startups solving this problem raised money in the last 24 months | Crunchbase news, TechCrunch, accelerator lists |
| yc-rfs-match | Investor Validation · 3 | A current YC Request for Startups matches the idea | ycombinator.com/rfs (see [yc-fit-check](../yc-fit-check/SKILL.md)) |
| big-tech-capex | Investor Validation · 2 | Big-tech capex that feeds this sector | Earnings releases |
| china-five-year-plan | Investor Validation · 2 | China's current plan names this sector | Official plan summaries |
| government-industrial-policy | Investor Validation · 2 | Government money for this sector in the target country | Government programme pages |
| sovereign-wealth-fund-flows | Investor Validation · 2 | Named sovereign fund deals in this sector | Fund press releases |
| big-tech-partner-incentives | Offer Strength · 2 | Microsoft, AWS or Google partner programmes fund this kind of service | Partner programme pages |

## Pass 7 — Macro and timing (12 signals)

Use the **target country** from the market field. If several countries, use the largest one and say
so.

| key | criterion · wt | what scores high | where to look |
|---|---|---|---|
| gdp-growth | Ability to Pay · 1 | Healthy GDP growth | World Bank API `NY.GDP.MKTP.KD.ZG` |
| inflation-rate-trend | Ability to Pay · 1 | Stable or falling inflation | World Bank API `FP.CPI.TOTL.ZG` |
| interest-rate-central-bank-policy | Ability to Pay · 1 | Steady or falling rates | Central bank site |
| currency-fx-trend | Ability to Pay · 1 | Stable currency (affects buyers paying in USD) | Central bank or FX data |
| jobs-data | Ability to Pay · 1 | Low or falling unemployment | World Bank API `SL.UEM.TOTL.ZS` |
| business-confidence-pmi | Ability to Pay · 1 | PMI above 50 | Official PMI release |
| political-election-cycle | Problem Urgency · 1 | Stable politics, no buying freeze | News |
| time-of-year-season | Problem Urgency · 1 | Launch timing matches the buyer's budget or buying season | Industry budget calendars |
| regulatory-mandates | Problem Urgency · 2 | A rule with a deadline forces this buyer to spend on this | Regulator sites |
| government-regulatory-policy-change | Trigger Event · 1 | A recent law change creates a reason to buy now | Regulator sites, news |
| sector-hiring-demand | Trigger Event · 2 | The buyer's sector is hiring (each hire can trigger the need) | Statistics office, PMI employment index |
| sector-ma-activity | Trigger Event · 2 | Consolidation in the buyer's sector (re-tooling moments) | M&A reports, news |

## Criterion weights

The second score `score.py` prints uses fixed criterion points out of 100, shared within each
criterion in proportion to the signal weights above.

| Criterion | Points |
|---|---|
| ICP Clarity | 8 |
| Customer Pain | 7 |
| Problem Urgency | 5 |
| Trigger Event | 5 |
| Keyword Demand | 5 |
| Ability to Pay | 10 |
| Audience Reachability | 12 |
| Audience Specificity | 8 |
| Offer Strength | 10 |
| Message–Problem Fit | 8 |
| Conversion Potential | 7 (no campaign-level signal yet, so it never counts) |
| Competitor Landing Pages | 8 |
| Differentiation | 7 |
| Investor Validation | 0 |
