# Campaign Validation Report — {campaign name}

**Date:** {YYYY-MM-DD} · **Run by:** {name} · **Mode:** {standard / quick}
**Tools available this run:** web search {yes/no} · web fetch {yes/no} · CRM {yes/no} · contact database {yes/no}
**Could not do this run:** {plain list of anything unavailable, or "nothing: all tools available"}

> Every finding below comes from a source opened during this run, or from the pitch itself. Nothing
> is scored from memory. Signals we couldn't reach are listed as "can't access" and left out of the
> score. Signals we searched for and didn't find score 0.

## The pitch

I help **{who}** solve **{problem}** so they can **{outcome}**. We do it with **{product}**, and the
offer is **{offer}**.

Target country used for macro signals: {country}. Search terms used: {terms}.

## Result

{Paste the Markdown block printed by score.py here, unchanged.}

## In short

- **Strongest evidence:** {1–2 sentences, citing signal keys, e.g. `audience-podcasts`}
- **Biggest concern:** {1–2 sentences, citing signal keys}
- **What's missing:** {the highest-weight signals we couldn't access, in one sentence}

## Recommendations

### Make this campaign work
{3–5 changes, highest impact first. Each says what to change in the pitch, targeting or offer, and
which finding supports it (signal key + source). Rewrite pitch fields where the evidence points to a
sharper version.}

### Other campaigns the evidence points to
{Required when the verdict is Mixed, Weak or Not enough evidence; optional otherwise. 1–3 ideas, each
built only from findings in this report:}

**{Idea name}**: I help {who} solve {problem} so they can {outcome}.
- **Why:** {the finding(s) that point here: signal key, quote, source}
- **Should score better on:** {criteria, and why}
- **Check first:** {the one thing to verify before investing}
- *Hypothesis, not validated. Run the validator on it before spending.*

### To get a verdict
{Only when coverage is under 60%: the specific missing signals, ranked by weight, and how to get each
one (a tool, an export, five customer calls).}

## Signal ledger

### Pass 1 — Pitch
| Signal | Status | Score | Evidence | Source |
|---|---|---|---|---|
| {label} (`{key}`) | Found / Not found / Can't access / Not checked / Failed truth check | {0–5 or –} | "{exact quote or figure}" | {URL or tool + filter} |

{Repeat the table for passes 2–7.}

## Searched, not found (scored 0)
| Signal | What was searched |
|---|---|

## Can't access (left out of the score)
| Signal | Weight | Why |
|---|---|---|

## Not checked this run (left out of the score)
| Signal | Weight | Why |
|---|---|---|

## Truth check
- Sources opened this run: {n}
- Re-opened and confirmed: {n} (every score of 4–5, every source in Keyword Demand and Audience
  Reachability, and at least 1 in 3 of the rest)
- Failed and removed: {n}, listed: {signal: what didn't match}
- Unsourced claims in this report: **0** {if not 0, the report is not finished}

## Limitations
{Secondary sources capped at 3. Any signals that fit this idea poorly. Anything else the reader should
know before acting on this report.}

*Evidence ledger: `{report file name}.ledger.json`, saved next to this report.*
