---
name: pmf-desk-validation
description: Runs a desk-research PMF validation of a service offer before any money is spent — scores 54 tiered signals (with red flags) from live, cited evidence about comparable providers, stress-tests the offer's assumptions, checks the pitch against real buyer language, scans eight channels, and produces a GTM outmap (organic, paid sprint or hybrid) with thresholds and kill signals. Use when a founder asks "validate this offer before we launch", "is there PMF evidence for this?", "which channel should we test first?", or is on step 6 of the services GTM bootcamp.
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: founder-studio
---

# PMF Desk Validation

Step 6 of the [services GTM bootcamp](../services-gtm-bootcamp/SKILL.md) and the last desk step before real-world testing. It answers one question: does public evidence today show that offers like this one, in this niche, produce strong PMF behaviour? Then it tells the founder exactly how to test — which channel, which message angles, how much to spend, what success looks like and when to stop. Most validation tools stop at "here's what we found"; the outmap is the part founders actually use.

This is not a PMF claim. PMF is earned only through the founder's own paid buyer interactions. A STRONG result means "the pull behaviour we want is observable today for similar offers" — not "this founder will produce it". Once the founder has deals, re-score with [pmf-signal-scorecard](../pmf-signal-scorecard/SKILL.md).

## When to use

- After [service-offer-design](../service-offer-design/SKILL.md), before ads or outreach.
- When a founder wants evidence, not opinions, before committing budget.
- To choose between organic outreach and a paid validation sprint.

## Inputs

- The Step 5 handoff block (lead offer, starter offer, market branch, target buyer, triggers, channel, carry-forward pain, gap and threat). Ask for it if missing. No new assumptions are added here.
- Web search. **Mandatory.** If unavailable, stop and tell the user.

## Outputs

A document in the order below, saved where the founder keeps their work, plus the verdict and the execution handoff block pasted in chat. [signal-table.md](signal-table.md) holds the full scoring table, multipliers, totals and verdict rules.

## Non-negotiable rules

1. Score every one of the 54 rows. No skipping.
2. Every Found or Partial carries a citation. If you can't cite it, it's Not found.
3. At least 10 distinct sources, mixed across reviews, forums, case studies, pricing pages, job ads, news and keyword data.
4. Sources 24 months old or newer; flag anything older and use it only if nothing recent exists.
5. One short line of comment per row.
6. Never fabricate a plausible example. "Not found" is an honest and useful answer.
7. The limitations disclaimer goes at the top.

## Steps

1. **Carry forward the context.** Top pain, niche and geography, lead and starter offers, market branch, why-now catalyst. These shape the search queries.

2. **Research sweep and scoring.** Useful patterns: "[service] agency reviews"; "[pain] consultant case study"; "switched from [incumbent] to"; "[niche] retainer"; Reddit and LinkedIn searches for the exact pain phrasing from Step 1; reviews that mention price; an audit of top providers' content for the education red flag; keyword volume. Score every row Found / Partial / Not found using [signal-table.md](signal-table.md), compute category subtotals and the grand total, then apply the verdict thresholds and overrides. Done when the table is complete and the verdict states whether an override applied.

3. **Message resonance.** Quote the lead offer's pitch sentence and check each phrase against the buyer language found in the sweep. List the search terms and hashtags buyers actually use. Name any common objection the positioning ignores. If there is a mismatch, rewrite the pitch sentence in the buyers' words.

4. **Offer stress test.** Up to five unproven assumptions that would change the whole go-to-market if wrong:

   | Assumption | Risk (high/med/low) | What happens if wrong | How to test in the live phase |
   |---|---|---|---|

5. **Channel signal scan.** Score eight channels Strong / Partial / None from direct evidence, each Strong row with a source.

   | Channel | Strong looks like | Where to look |
   |---|---|---|
   | Paid — LinkedIn ads | Competitors running offer-led ads to this niche; published CPL benchmarks | LinkedIn Ad Library |
   | Paid — Meta / Google | Competitor ads live; commercial-intent keywords with paid coverage | Meta Ad Library, Google Ads Transparency Center, keyword tools |
   | Organic LinkedIn | 3+ niche providers posting often with real engagement on this exact pain | LinkedIn search |
   | Communities | An active niche community of 1k+ members where the pain comes up weekly | Slack/Discord directories, Reddit, forums |
   | Podcasts / guest spots | 3+ active niche podcasts; past guests selling similar services | Podcast directories |
   | SEO / content | Commercial-intent keywords with weak results pages | Keyword tools, search results |
   | Cold outbound | ICP titles easy to find; contact data plentiful for the niche | Contact databases, LinkedIn |
   | Events | A niche event this buyer attends; sponsors include similar services | Event directories, sponsor pages |

   **Decision rule:** paid channels Strong → Path B is best backed. Only organic, community or podcast Strong → Path A. Both → Path C. The PMF verdict sets the budget ceiling; the channel scan sets the path.

6. **GTM outmap.**
   - **Path A — organic first** (time-rich, cash-light founder): three channels from the Strong rows; three message angles tied to the one-sentence offers; cadence (e.g. 10 DMs a day and 3 posts a week for 30 days); tooling budget around $0–200; day-14 and day-30 thresholds.
   - **Path B — paid validation sprint**: the Strong paid channels; three ad angles and formats; around $100–150 across three angles over 7 days (a starting assumption); targeting by title, industry, size, geography; day-7 thresholds.
   - **Path C — hybrid**: Path B in week 1 to find the winning angle, then that angle across Path A channels in weeks 2–4.

   State the recommended path with a one-line rationale citing specific channel-scan rows. Then:
   - **Three message angles**, each a different entry point to the same pain (trigger, fear, aspiration): angle name, opening line in buyer language, core hook, best channel, hypothesis.
   - **Success thresholds** — specific and measurable, never "good engagement":

     | Metric | Minimum | Strong | What it tells us |
     |---|---|---|---|

   - **Kill signals** — results that trigger a stop, e.g. "0 replies from 50 messages across 3 angles". For each, say where to go back to: offer redesign (Step 5) or market pivot (Step 3).

7. **Founder verdict.** 3–5 plain sentences: the strongest signal, the weakest, the biggest risk to watch, what would change the verdict in 30 days, and what to do in the next 48 hours. Add one line the founder can repeat to stakeholders: "Desk validation came back [verdict] — [X]/100 with [N] T1 hits and [N] red flags. The strongest signal is [X]; the biggest risk is [Y]. We're not claiming PMF — the live test turns this into evidence."

8. **Execution handoff block.** Produce this, then stop.

```
════════════════════════════════════════════════
EXECUTION HANDOFF — OUTPUT FROM DESK VALIDATION
════════════════════════════════════════════════
VERDICT: [STRONG / MODERATE / WEAK]   OVERRIDE: [none / which]
TOTAL SCORE: [X/100]  T1 HITS: [N/17]  RED FLAGS: [N/12]  SOURCES: [N]

LEAD OFFER: [name] — pitch (research-refined): [sentence] — price anchor: [range]
STARTER OFFER: [name] — [pitch sentence]
TRIGGER TO LEAD WITH: [strongest trigger from research]

TOP 3 SIGNALS FOUND: [signal + source] x3
TOP RED FLAGS: [red flag + source]
STRONG CHANNELS: [channel + evidence + source]

RECOMMENDED PATH: [A / B / C] — [one-line channel-evidence rationale]
FIRST ACTION (next 48 hours):
MESSAGE ANGLES: 1. [name — opening line] 2. ... 3. ...
BUDGET (if paid): [$X on platform over N days]   TIMELINE: [N weeks]
SUCCESS THRESHOLD: [the single most important metric and minimum]
KILL SIGNAL: [the single result that stops the test]
RISK FLAGS TO WATCH: 1. 2.
════════════════════════════════════════════════
```

**Limitations disclaimer** (top of the document): "This report is AI-assisted research based on public sources retrieved by live web search on [date]. It scores public market evidence for comparable providers. It is not a PMF claim — PMF is earned only through your own paid buyer interactions."

## Quality checks

- All 54 rows scored; 10+ distinct sources; sources dated.
- Subtotals, grand total, verdict and any override documented.
- All eight channels scanned, and the recommended path cites Strong or Partial rows with sources.
- Thresholds and kill signals are numbers, not adjectives.
- Budgets are realistic for a services founder, not enterprise marketing figures.

## Pitfalls

- **Mistaking desk evidence for PMF.** Say so in the report and in the founder line.
- **Three angles that are one angle.** Vary the entry point, not the wording.
- **High-ticket offers through cold paid ads alone.** Trust-heavy offers rarely convert that way; weigh channel–offer fit, not just channel presence.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
