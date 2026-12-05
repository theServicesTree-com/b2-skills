---
name: market-research-sprint
description: Runs a one-week market research sprint that names a narrow segment, finds the buyer's real pain from evidence rather than guesses, sizes it crudely but defensibly, and produces a one-page market brief a campaign can be built on. Use when someone says "should we go after this market", "who is the buyer", "size this opportunity", "write a market brief", or "we can't name the client's pain".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: gtm-strategy
---

# Market Research Sprint

The upstream work. It does not generate leads; it decides which lead-generation play is
worth running at all. Every channel playbook assumes you already know the segment, the
buyer, the pain and what they will pay. This sprint gets you there in a week by staying
narrow: if you cannot list the members of a segment, you cannot sell to it, and you
certainly cannot research it.

## When to use

- A new market, service line or product is being considered.
- A campaign is stuck because nobody can describe the buyer's pain precisely.
- Before any paid spend in an unfamiliar segment.

Run once per market; refresh when the market moves, not on a calendar.

## Inputs

- A candidate market and offer pairing.
- Whatever you already know: past clients in the segment, lost deals, notes from calls.
- Access to a company database and 8 to 12 people in the segment willing to talk.

## Outputs

A one-page market brief:

- Segment definition, with a named list of at least 50 companies.
- Buyer: title, what they own, who else signs.
- Pain: in the buyer's own words, with how often you heard it.
- Willingness to pay: what they pay today for the problem (including staff time).
- Size: crude TAM / SAM / SOM.
- Incumbents: who they use now, including "a spreadsheet and an intern".
- Recommendation: go, no-go, or narrow further.

## Steps

1. **Define the segment narrowly enough to list it.** Industry, size band, geography,
   trigger (for example "UK logistics firms, 50 to 500 staff, that just changed ERP").
   Done when you have 50 named companies. If you can't get to 50, it's too narrow; if you
   can't stop at 5,000, it's too broad.
2. **Mine what you already have.** Past deals, lost-deal notes, call recordings, support
   tickets. Done when you have a draft list of suspected pains, each tagged with its source.
3. **Run 8 to 12 short interviews.** Ask about the last time the problem happened, what it
   cost, what they tried, and who decided. Do not pitch. Done when new interviews stop
   producing new pains.
4. **Rank pains by frequency and cost.** A pain mentioned by 7 of 10 buyers and costing
   real money beats a clever one mentioned by 2.
5. **Size it crudely.** Count of companies in the segment times a realistic annual spend on
   the problem gives TAM; the share you can reach gives SAM; what you could win in 2 to 3
   years with current capacity gives SOM. Getting the order of magnitude wrong is the
   failure; a wrong percentage is not.
6. **Check who already serves it.** Hand off to
   [competitive-analysis](../competitive-analysis/SKILL.md) rather than doing it here.
7. **Write the brief** and record it on the campaign in your CRM or campaign tracker so
   every later play inherits the segment, buyer and pain. Mark any unverified figure
   `[needs confirmation]`.
8. **Decide.** Go, no-go, or narrow. If two segments are close, test both with
   [pmf-variations](../pmf-variations/SKILL.md).

## Measure it

| Key | Meaning | Input or derived |
|---|---|---|
| segment_companies | Named companies on the segment list | Input |
| interviews_done | Buyer interviews completed | Input |
| pain_mentions | Interviews in which the top pain came up | Input |
| top_pain_share | pain_mentions / interviews_done | Derived |
| days_to_brief | Days from start to finished brief | Input |

## Benchmarks

Starting assumptions:

- If the brief takes more than a week, the segment is too broad.
- A top pain that appears in fewer than half the interviews is not yet the lead message.

## Tools worth using

- Apollo, Crunchbase or LinkedIn Sales Navigator to build the named list.
- Google Trends and SparkToro for demand and audience signals.
- Fathom, Otter or your meeting recorder for interview notes, with permission.
- Public filings, trade association member lists and job postings as cheap evidence.

## Pitfalls

- Defining the segment by an abstraction ("SMEs") nobody can list.
- Treating desk research as interviews.
- Pitching in interviews, which turns research into polite agreement.
- A size estimate with false precision.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
