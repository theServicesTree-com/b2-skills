---
name: hr-health-check
description: Runs a quarterly HR health check on a business across nine dimensions (headcount, attrition, open roles, recruitment funnel, compliance, performance cycle, leave, key-person risk, wellness), rates each Green, Amber or Red, and ends with the three most urgent actions. Use when someone says "HR health check", "quarterly HR audit", "how is our HR doing", "run an HR review" or "check HR compliance before the review cycle".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-ops
---

# HR Health Check

A one-page, evidence-based read on whether a business's people function is in order. It scores nine
dimensions on a simple traffic-light scale from the records that actually exist, treats a missing
record as a finding rather than a gap to skip, and forces a ranked top-three action list. Run it
every quarter and before each performance-review cycle, so attrition and compliance risks shape
the review agenda instead of surprising it.

## When to use

- A quarterly HR review is due for the business (or for a client you run HR for).
- Before a semi-annual or annual performance-review cycle.
- After a spike in exits, a failed audit, or a new acquisition whose HR state is unknown.

## Inputs

| Input | Required | Notes |
|---|---|---|
| Business name | Yes | The entity being checked. |
| Period | No | Defaults to the current quarter. |
| Employee list / contract index | Yes | Active staff, roles, start dates, contract and NDA status. |
| Exit records for the period | No | Leavers, dates, voluntary or involuntary. |
| Recruitment pipeline | No | Open roles, dates opened, CVs screened, interviews, offers, acceptances. |
| Performance records | No | Reviews due and completed; active improvement plans (PIPs). |
| Leave and attendance log | No | Balances, absences, late arrivals. |
| Compliance checklist | No | Statutory registrations, tax deductions, signed contracts. |
| Existing HR risk register | No | Used in step 5. |
| Output format | No | Chat summary (default) or a saved report. |

## Outputs

- A health-check report: one row per dimension with status and a one-line finding.
- An overall rating: Healthy, Needs attention, or At risk.
- The top three actions, ranked by urgency.
- Optionally, an updated risk register and a quarterly KPI scorecard.

## Steps

1. **Gather the records.** Collect every input above that exists. For each one that does not,
   write "Not on file" against the related dimension. Done when each of the nine dimensions has
   either evidence or a "Not on file" note. Never drop a dimension because data is missing.
2. **Check each dimension** against this table.

   | Dimension | What to check |
   |---|---|
   | Headcount and structure | Current vs planned headcount; is the org chart current? |
   | Attrition | Leavers this period; voluntary vs involuntary; any cluster by team or manager. |
   | Open roles | Unfilled positions; days open vs the time-to-fill target. |
   | Recruitment funnel | CVs screened, interviews held, offers made, offers accepted (raw counts). |
   | Compliance | Signed contracts and NDAs on file; statutory registrations current; payroll tax deductions current. |
   | Performance cycle | Reviews due vs completed; active PIPs and their deadlines. |
   | Leave and attendance | Are leave balances accurate? Any excessive absenteeism? |
   | Key-person risk | Single points of failure in critical roles; is there cover or documentation? |
   | Wellness | Concerns raised in one-to-ones, surveys or wellness sessions. |

   Statutory items vary by country. Use the local equivalents, for example pension and social
   security registration (EOBI and provincial social security in Pakistan, workplace pension
   auto-enrolment in the UK, state unemployment insurance in the US). Done when each dimension
   has one factual finding.
3. **Rate each dimension.**
   - **Green**: no issues; records current.
   - **Amber**: minor gaps; one or two items need attention.
   - **Red**: a significant issue that needs action now.

   Any role open more than 45 days is Red. A missing signed contract or NDA for a current
   employee is Red. Done when every row has a rating and the rating follows from the finding.
4. **Set the overall rating and top three actions.** Overall is At risk if any dimension is Red
   in Compliance or Key-person risk, or if three or more dimensions are Red; Needs attention if
   any dimension is Amber or Red; otherwise Healthy. Rank actions by legal exposure first, then
   delivery risk, then cost. Each action names an owner and a date. Done when there are exactly
   three actions.
5. **Cross-check the risk register.** If a register exists, mark any risk that materialised this
   period and add any new Red finding as a risk. Done when the register and the report agree.
6. **Save and record metrics (if asked).** Save the report as
   `HR Health Check - <Business> - <YYYY-Q#>`. If a quarterly HR KPI scorecard exists, add this
   period's raw counts: headcount, leavers, open roles, days open per role, offers, acceptances,
   reviews due, reviews completed, active PIPs.

## Output format

```
HR Health Check: <Business>
Period: <Quarter>   Date: <today>   Prepared by: <name or team>

| Dimension | Status | Key finding |
|---|---|---|
| Headcount and structure | Green/Amber/Red | <one line> |
| Attrition | | |
| Open roles | | |
| Recruitment funnel | | |
| Compliance | | |
| Performance cycle | | |
| Leave and attendance | | |
| Key-person risk | | |
| Wellness | | |

Overall: Healthy / Needs attention / At risk

Top 3 actions
1. <action> (owner, due date)
2. <action> (owner, due date)
3. <action> (owner, due date)
```

## Benchmarks

Starting assumptions. Replace them with your own targets once you have a few quarters of data.

| Measure | Starting assumption |
|---|---|
| Time-to-fill (role approved to offer accepted) | 30 days target |
| Open role turns Red | More than 45 days open |
| Cadence | Quarterly, plus once before each review cycle |

## Quality checks

- Every finding cites a record, or says "Not on file".
- Counts are raw numbers (leavers, offers, acceptances). Rates are worked out from them, never
  entered directly.
- No dimension is rated Green when its evidence is "Not on file". Use Amber at best.
- The top three actions are specific and assigned to someone. "Improve compliance" is not an action.

## Pitfalls

- **Waiting on compliance gaps.** A missing contract or an unregistered employee is escalated to
  the business owner the same day, not held for the next quarterly report.
- **Health check after the reviews.** Run it before the performance cycle
  ([employee-performance-review](../employee-performance-review/SKILL.md)), not after.
- **Copying statutory rules across countries.** The compliance line must reflect the local
  rules. When unsure, mark it `[needs confirmation]` and ask local counsel or a payroll provider.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
