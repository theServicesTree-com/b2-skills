---
name: campaign-brief
description: Writes a one-page marketing campaign brief for a client or for your own firm - measurable objective, audience, channel, budget split, creative plan, KPI targets and reporting cadence - grounded in the client's existing context. Use when someone says "create a campaign brief", "plan a campaign for <client>", "brief a new LinkedIn lead-gen campaign", or "set up <campaign> for <client>".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Campaign Brief

Most campaigns fail before launch because nobody wrote down what success looks like. A brief forces three decisions early: one measurable objective, one primary audience and one primary channel. Everything else (creative, budget split, KPIs) follows from those. This skill reads what you already know about the client, writes the brief, sets KPI targets from channel benchmarks when none are given, and flags budget or audience-overlap risks before money is spent.

## When to use

- Starting any paid or organic campaign for a client or for your own firm.
- A client asks "what would a campaign look like?" and you need a concrete proposal.
- Re-briefing a campaign that is underperforming.

## Inputs

| Field | Required | Notes |
|---|---|---|
| Client or brand | Yes | Used to load context |
| Campaign goal | Yes | Lead generation, brand awareness, event promotion, product or service launch, retention |
| Primary channel | Yes | LinkedIn, Google, Meta, email, content, PR, or multi-channel |
| Run dates | No | Start and end; "TBD" if unknown |
| Budget | No | Total or monthly, with currency |
| Target audience | No | If blank, taken from client context |

Client context, if it exists: a client overview (who they are, what they sell), the engagement scope, the current content strategy (tone, channels), and any lead-generation plan. Ask the user where these live, or ask them to paste the essentials.

## Outputs

- `campaign-brief.md` in a campaign folder named `YYYY-MM_<client-slug>-<channel>-<goal>` (for example `2026-06_acme-linkedin-leadgen`), inside the user's chosen output location.
- A short summary in chat: objective, audience, channel, budget, top three KPIs.

## Steps

1. **Load client context.** Read the client overview, scope, content strategy and lead-gen plan. Extract the ICP, value proposition, current channels and any active campaigns. Done when you can state the ICP in one sentence and list active campaigns.
2. **Check for overlap.** If an active campaign already targets the same audience on the same channel, flag possible audience overlap and ask whether to proceed, merge or exclude audiences. Done when the user has decided.
3. **Create the campaign folder.** Use the slug format above. If your team keeps a campaign-brief template, copy it rather than starting blank. Keep budgets, client contact details and real names out of file and folder names.
4. **Populate the brief.**

   | Field | How to fill it |
   |---|---|
   | Campaign name | Goal + channel + client |
   | Client | Client name |
   | Campaign owner | The person accountable (ask) |
   | Run dates | Input, or "TBD" |
   | Objective | Restate the goal as a number and a deadline: "Generate 15 qualified leads in 8 weeks" |
   | Target audience | From context or input: titles, company size, industry, geography, trigger |
   | Budget | Input; if a total is given, split it into line items by format and phase |
   | Creative plan | 2 to 3 ad types or content formats that suit the channel |
   | KPIs | Targets from the user or from the benchmark table below |
   | Reporting | Default: weekly summary to the client, full report at month end |
   | Risks and assumptions | Overlap, thin budget, missing tracking, unproven offer |

   Done when no field is blank (use "TBD" or `[needs confirmation]` rather than leaving gaps).
5. **Set KPI targets.** If the user gave none, use the benchmarks below and say they are starting assumptions to be replaced by the client's own data after 2 to 4 weeks. Done when each KPI has a target and a source (user or benchmark).
6. **Flag for approval.** If the campaign type is new for this client, or the monthly budget is above the threshold your team sets for sign-off, draft a short note to the approver: subject "New campaign brief ready: <client> - <campaign>", body with goal, channel, budget, dates and the brief's location. Do not send it without the user's go-ahead.
7. **Confirm.** Output the completion table and the chat summary.

## Benchmarks

Starting assumptions for B2B services; replace with the client's own history as soon as it exists.

| Channel | CTR target | Cost per lead target | Conversion rate target |
|---|---|---|---|
| LinkedIn sponsored content | above 0.5% | under USD 80 | above 2% |
| LinkedIn lead gen form | above 1.5% | under USD 50 | above 8% |
| Google search | above 5% | set from client's deal value | above 3% |
| Meta (cold audience) | above 1% | set from client's deal value | above 1.5% |
| Email outreach | above 25% open, above 3% reply | n/a | n/a |
| Content / organic | track reach and saves | n/a | n/a |

For cost-per-lead on Google and Meta, work back from the client's average deal value and close rate rather than using a generic figure.

## Output format

Completion table in chat:

| Step | Status |
|---|---|
| Client context loaded | Done |
| Overlap checked | Done / Flagged |
| Campaign folder created | Done |
| Brief populated | Done |
| Approval note drafted | Done / Not needed |

Then the summary: objective, audience, channel, budget, top three KPIs.

## Quality checks

- The objective contains a number and a date.
- There is one primary audience and one primary channel; secondary ones are labelled as such.
- Every KPI target says whether it came from the user or from benchmarks.
- KPI tracking records raw counts (impressions, clicks, leads, qualified leads, meetings); rates are derived from them.
- No budget figures, client names or contact details appear in file names.

## Pitfalls

- Briefing several goals at once ("awareness and leads and hiring"). Split into separate campaigns.
- Setting cost-per-lead targets without knowing the client's deal value.
- Launching without conversion tracking. Add "tracking verified" to the risks section until it is.

Next steps once the brief is approved: write the ad copy with [paid-ad-copy](../paid-ad-copy/SKILL.md).

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
