---
name: campaign-idea-validator
description: Validates a go-to-market campaign idea against 79 campaign signals using only real, sourced evidence gathered in the run, then gives two scores, a pursue / rework / don't-pursue verdict with an evidence-coverage floor, concrete fixes, and alternative campaigns the evidence points to. Use when someone asks to "validate", "evaluate" or "score" a campaign idea, asks "should we run this campaign?", or wants a campaign validation report.
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: founder-studio
---

# Campaign Idea Validator

A campaign scorecard that refuses to make things up. It checks 79 signals across seven research passes, records every finding in an evidence ledger with an exact quote and a source opened during the run, and lets a script — not the model — calculate the score. Anything it could not reach is left out of the score and listed at the top of the report. A wrong "pursue" can cost a founder months and a budget, so honesty rules override everything else here.

## When to use

- Before spending money or outreach time on a campaign.
- To compare two campaign ideas on the same evidence standard.
- After a campaign underperforms, to see which criterion was weak.

## Hard rules: no made-up evidence

1. **Never invent anything.** No facts, numbers, names, competitors, quotes, dates or URLs that you did not see in a tool result during this run.
2. **Your own knowledge is not evidence.** Use it to decide where to search, never to score.
3. **Every URL comes from a search or fetch result in this run.** Never type one from memory or guess one from a pattern.
4. **Quote, don't paraphrase.** Each "found" signal carries the exact phrase or figure (25 words or fewer) as it appears in the source.
5. **Keep the statuses honest:**
   - **Found** — you opened the source and it says what you claim. Score 0–5.
   - **Searched, not found** — the right source was reachable, you searched it properly (list the searches), and nothing relevant exists. Scores **0** and counts.
   - **Can't access** — paywall, login, JS-only page, no connector, a paid tool, an error. **Left out** of the score. Never call this "not found".
   - **Not checked** — not attempted (quick mode, time). Left out.
   - **Failed truth check** — the claim did not survive re-checking. Left out.
6. **When unsure between two scores, take the lower one.**
7. **Never do the maths yourself.** [score.py](score.py) calculates every score. Paste its output unchanged.
8. **Every recommendation and alternative idea points to a finding in the ledger** (signal key + source). No generic advice.
9. **Say what you could not do at the top of the report**, not buried at the end.
10. **Read-only.** Never write to a CRM or campaign tool, and never spend paid enrichment credits without the user's explicit go-ahead.

## Inputs

One of:
- the five pitch fields: who you help, the problem, the outcome, your product, your offer;
- an existing campaign record from your campaign tracker (read it, don't change it);
- a loose idea in a sentence or two.

Optional: target country; "quick" for a cheaper run.

Files this skill uses: [signals.md](signals.md) (what to check for each signal, what scores high, where to look), [score.py](score.py) (the only place a score is calculated), [templates/validation-report.md](templates/validation-report.md) (the report layout). Read the first and last in full before starting.

## Outputs

- `Campaign Validation - <short name> - <YYYY-MM-DD>.md` — the report, following the template.
- `Campaign Validation - <short name> - <YYYY-MM-DD>.ledger.json` — the evidence ledger `score.py` scored.
- A short chat summary: both scores, band, evidence coverage, verdict, the top three recommendations, alternative ideas in one line each, and where the report was saved.

## Steps

### 1. Check tools and cost

- List the tools this session has: web search, web fetch, CRM access, a contact database. Every signal that depends on a missing tool will be **can't access**; list the missing tools at the top of the report.
- If web search is missing, warn the user before starting: most signals need it, and the run will almost certainly end as "Not enough evidence".
- Tell the user the expected cost. A standard run (all 79 signals) typically uses 100–180k tokens; quick mode 50–80k. Treat these as starting assumptions. If the estimate goes well past 200k, stop and ask before continuing.

Done when the user knows what is missing and has accepted the cost.

### 2. Pin down the pitch

- Fill the five fields. From a loose idea, draft them and **get the user's OK before researching**. Never research a pitch the user has not confirmed.
- Settle the target country (for macro signals) and 3–6 search terms: the problem in buyer words, the solution category, the buyer's role and industry. Show them with the pitch.

Done when the user has confirmed the pitch, country and search terms.

### 3. Research: seven passes

Run passes 1–7 from [signals.md](signals.md) in order. One search often serves several signals; reuse results. Write each ledger row **as you go**, to a JSON file, not from memory at the end:

```json
{"key": "direct-competitor-count", "status": "found", "score": 2,
 "evidence": "<exact phrase from the page>",
 "source": "<URL opened in this run>",
 "source_type": "primary", "checked_at": "YYYY-MM-DD"}
{"key": "jobs-to-people-ratio", "status": "cant_access", "score": null,
 "reason": "needs LinkedIn skill counts; no tool for it"}
{"key": "stack-overflow-tag-growth", "status": "not_found", "score": 0,
 "searched": ["stackoverflow.com/tags filter '<term>'", "web: '<term>' stack overflow tag"]}
```

`source_type` is one of `primary`, `secondary` (capped at 3), `pitch`, `own-data`.

**Quick mode:** run passes 1, 2 and 3 in full, then the five highest-weight signals in each of passes 4 and 5. Mark the rest `not_checked` with reason "quick mode".

Done when all 79 signals have a row.

### 4. Truth check (mandatory, before scoring)

1. Every `found` row has a source from a tool result in this run, an exact quote and a date. Fix or downgrade any that don't.
2. **Re-open and confirm** the quote is there and supports the score for: every score of 4 or 5; every source in Keyword Demand and Audience Reachability (the two heaviest criteria); and at least one in three of the rest.
3. If a check fails, search again once. If the claim still cannot be supported, set `status: "unverified"`, `score: null`, and put what didn't match in `reason`. Never quietly keep it.
4. Every `not_found` row lists at least two distinct searches, or the specific database checked, and that source was reachable. If it wasn't reachable, it is `cant_access`.
5. Count sources opened, re-confirmed and removed for the report's Truth check section.

Done when the report could not contain a single unsourced claim.

### 5. Score

Save the ledger as `{"signals": [ ...79 rows... ]}` and run:

```
python -X utf8 score.py "<ledger.json>"
```

If it prints `LEDGER REJECTED`, fix the listed problems with real evidence or the correct status — never by inventing evidence — and run it again. Paste the Markdown block it prints into the report unchanged.

How it scores, for reference:
- **Score** = Σ(signal score × weight) ÷ Σ(5 × weight) across `found` and `not_found` signals. Excluded signals are in neither sum.
- Two scores from the same evidence: **signal weights** (each signal's own weight) and **criterion weights** (fixed points per criterion, shared within each criterion by signal weight; table in [signals.md](signals.md)).
- **Bands:** Hot 75+ · Promising 60–74 · Mixed 45–59 · Weak under 45.
- **Evidence floor:** if under 60% of the signal weight could be checked, the verdict is "Not enough evidence yet", whatever the score.
- **Verdict** follows the signal-weight band. If the criterion-weight score lands in a different band, the verdict says so.

### 6. Recommendations

- **Make this campaign work:** 3–5 changes, highest impact first, aimed at the weakest high-weight criteria. Each names the finding behind it. Where the evidence points to a sharper pitch, rewrite the field.
- **Other campaigns the evidence points to:** required when the verdict is Mixed, Weak or Not enough evidence. Give 1–3 ideas built from what the research turned up — an unserved segment from the white-space check, a pain that showed up more strongly for a different audience, a channel full of the right people, a competitor gap. Each is in pitch form, cites its findings, names the criteria it should improve and the one thing to verify first, and is labelled *"Hypothesis, not validated. Run the validator on it."*
- **To get a verdict:** when coverage is under 60%, list the missing high-weight signals and how to get each one.

### 7. Write and hand over

Write the report and the ledger where the user keeps research (ask if unknown). Then give the chat summary. Lead with the verdict and the two scores, and say plainly what could not be checked.

## Quality checks

- 79 ledger rows, each with a valid status; `score.py` accepted the ledger.
- Missing tools listed at the top of the report.
- Unsourced claims in the report: zero.
- Every recommendation and alternative cites a signal key and a source.

## Pitfalls

- **Paid tools.** Many signals need SparkToro, Bombora, ad-platform audiences or paid enrichment. They will usually be **can't access**. That is expected, and it is why the evidence floor exists.
- **Signals that fit tech ideas better than services** (Stack Overflow tags, GitHub activity, Hacker News). Under the rules they score 0 when searched and not found. If that proves too harsh for your portfolio, remove them from `score.py` and `signals.md` together.
- **Treating the score as a forecast.** It is a prioritisation and validation tool: is there enough evidence to justify testing, and what should improve first? Over time, compare score to actual campaign results and recalibrate the weights.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
