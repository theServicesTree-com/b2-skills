---
name: backlog-value-scoring
description: Estimates a rough annual-dollar value band for each backlog task, using value = task base (scope tier) x reach weight (how many businesses it lifts), so a board can be sorted by impact instead of only by gut-feel priority. Works for a single task or a whole board, explains every score, and is deliberately coarse. Use when someone says "score the backlog", "infer task value", "prioritise by impact", "what's this task worth" or "rank our tasks by value".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-ops
---

# Backlog Value Scoring

Priority labels drift: everything becomes "High" eventually. A rough dollar figure is harder to
inflate and easier to compare. This skill gives every task one of five value bands, using two
factors you can see and argue about. **Scope** is how big the change is. **Reach** is how many
businesses or customers it lifts. Work that benefits every business in a portfolio scores
highest. Work for a single business is scaled by that business's customer value. It is a tool
for ordering tasks, not for accounting.

## When to use

- A backlog has grown past the point where anyone can rank it by reading it.
- Several businesses or business units share one platform or team, and you need to weigh shared
  work against work for one of them.
- Refreshing scores after a quarter's change in customer value.

## Inputs

| Input | Required | Notes |
|---|---|---|
| Tasks | Yes | Title, description, tags; priority and board if available. |
| Business list with value tiers | No | Each business or unit you do work for, tiered by customer lifetime value (see step 4). Without it, every task counts as platform-wide. |

## Outputs

For each task: a value band, the dollar estimate, and the reasons (scope tier, reach). Written
back to a "Value" field on the task if your tracker has one, after the user confirms.

| Band | Annual $ range |
|---|---|
| 1 | Under $1k |
| 2 | $1k-5k |
| 3 | $5k-15k |
| 4 | $15k-40k |
| 5 | $40k+ |

## The model

```
value ($/yr) = task_base x reach_weight
```

**Task base**: the intrinsic scope at full reach. The first tier whose keywords match the task
wins, so the strongest signals are checked first.

| Tier | Base ($/yr) | Example keywords |
|---|---|---|
| Strategic | 25,000 | launch, go live, productise, revenue, monetise, pricing, investor, market research, new product, website, capital, fundraising, advisor |
| Major | 15,000 | at scale, performance, new module, lifecycle, onboarding, migration, integration, copilot, security, authentication, matching, semantic search, forecast, dashboard |
| Feature | 7,000 | CRM, sync, import, reminder, scheduled job, report, enrichment, campaign, requisition, candidate, deal, email ingest, attachment, funnel, kanban, timesheet, checklist, notification, audit |
| Minor | 2,500 | fix, defect, bug, filter, column, field, refactor, backfill, cleanup, format, consistency, restore |
| Cosmetic | 600 | rename, font, icon, tooltip, colour, spacing, wording, typo, placeholder, label, button, menu |
| Default | 3,000 | Nothing matched. |

**Reach weight**: who the work lifts.

| Reach | Weight |
|---|---|
| Platform-wide (no single business named; lifts every business) | 1.00 |
| One business, high customer-LTV tier | 0.70 |
| One business, mid tier | 0.45 |
| One business, low tier | 0.30 |
| One business, pre-revenue or internal | 0.20 |

These numbers are starting assumptions. The keyword lists and tier weights are the tuning
surface. Adjust them, not the formula.

## Steps

1. **Collect the tasks** with title, description and tags. Strip formatting and lowercase the
   text for matching. Done when every task has searchable text.
2. **Pick the scope tier.** Check the tiers in order (Strategic first) and take the first match.
   If nothing matches, use Default. Done when each task has a base and the keyword that set it.
3. **Attribute reach.** Look for a business name (or an alias) in the title and tags. If one is
   found, use that business's tier weight. If none is found, the task is platform-wide (1.00).
   Done when each task has a weight and a reason.
4. **Set the business tiers** (first run, then quarterly). For each business, use average deal
   or contract value from your CRM as a proxy for customer lifetime value. Sort the businesses
   into high, mid, low and pre-revenue tiers. Write them down as a fixed list, not a live query,
   so scores don't shift between runs. Done when every business has one tier.
5. **Multiply and bucket.** value = base x weight, rounded, then put into a band. Done when each
   task has a band.
6. **Explain and review.** Show a table of task, band, dollar estimate, tier (and its keyword)
   and reach (and its reason). Ask the user to confirm or override before writing anything back.
   For judgement-heavy boards (hiring, hot leads, operations), suggest a human or model re-read,
   because keyword rules undervalue that kind of work.

## Worked examples

- "CRM list and search performance at scale (500K+ accounts)": Major ($15k) x platform-wide
  (1.00) = $15k, band 4 ($15k-40k).
- A new "My Tasks" screen for one low-tier business: Feature ($7k) x low (0.30) = $2.1k,
  band 2 ($1k-5k).

## Pitfalls

- **Treating the number as real money.** It is for ordering. Never put it in a forecast.
- **Keyword collisions.** "Performance" in "performance review" is not a scale task. Check the
  explanation column and override when the rule misfires.
- **Undervaluing platform work.** If shared improvements keep losing to single-business
  requests, check that business names are not leaking into platform task titles.
- **Stale tiers.** Re-tier the businesses quarterly, or when one's deal sizes change a lot.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
