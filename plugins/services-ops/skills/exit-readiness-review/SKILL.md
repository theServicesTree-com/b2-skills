---
name: exit-readiness-review
description: Prepares a clean exit from a portfolio company or partnership before offboarding starts. Runs a final KPI audit, lists open legal and compliance items, schedules an exit interview, starts the equity discussion with whoever owns the cap table, and briefs the relationship manager with a go or resolve-blockers-first call. Use when someone says "prepare the exit", "exit prep for", "start the exit process", "they're exiting the partnership" or "are we ready to offboard".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-ops
---

# Exit Readiness Review

Exits go wrong on loose ends: a client contract still on the old paper, an expired agreement,
an equity split nobody has discussed, open corrective actions that both sides quietly forget.
This review finds the loose ends while there is still time to fix them. It runs before any
offboarding work, and it ends with a clear call: proceed to offboarding, or resolve the
blockers first.

## When to use

- A partner or portfolio company has signalled a voluntary exit.
- A partnership is ending through performance problems, mutual agreement or the end of its term.
- You want a dry run of exit readiness for a business you may sell.

## Inputs

| Input | Required | Notes |
|---|---|---|
| Business name | Yes | |
| Exit reason | No | Voluntary, performance, mutual agreement, end of term. |
| Target exit date | No | |
| Equity held | No | Your stake, if known. |
| Last three KPI reports | Yes | Monthly or quarterly performance reports. |
| Agreements and compliance records | Yes | JV and client contracts, compliance declarations, any dispute files. |
| Cap table | No | For the equity discussion. |
| Relationship manager (RM) and equity owner | Yes | Who manages the relationship; who owns the cap table and equity decisions. |

## Outputs

- A final KPI audit, saved as `KPI Audit - <Business> - <Date>`.
- A legal and compliance checklist, saved as `Legal & Compliance Checklist - <Business> - <Date>`.
- An exit interview, scheduled.
- An equity discussion, started.
- An exit-prep summary for the RM, with a recommendation.
- The pipeline stage moved to "Exit preparation".

## Steps

1. **Final KPI audit.** Read the last three KPI reports and summarise:
   - The trend over the last quarter: improving, declining or flat, per headline KPI.
   - Unresolved aged issues or tickets.
   - Outstanding corrective actions, with owners and due dates.

   Save the audit. Done when every corrective action is listed as closed or open.
2. **Legal and compliance check.** Review agreements and compliance records for:
   - Unsigned or expired agreements.
   - Missing compliance declarations or certifications.
   - Legal disputes, or contract obligations not yet met.
   - Client contracts still on the partner's paper and not yet moved to the joint entity, or the
     reverse, depending on how the exit is structured.

   Log every item with an owner. Done when the checklist is saved, even if it says "none found".
3. **Schedule the exit interview.** Draft a calendar invite to the partner and RM, titled
   `Exit Interview - <Business>`. Agenda: performance review, lessons learned, closing out the
   relationship, agreeing on references. Send after approval. Record the output as a meeting note.
4. **Start the equity discussion.** Draft an email to the equity owner, subject
   `Exit Equity Discussion - <Business> - <Target date>`, asking them to review the cap table
   and schedule the equity discussion before the exit date. Send after approval.
5. **Brief the RM.** Draft an email, subject `Exit Preparation Summary - <Business>`, covering:
   - The exit reason and target date.
   - The KPI audit outcome, in three lines.
   - Open legal and compliance items.
   - The exit interview date.
   - That the equity discussion has started.
   - The recommendation: **proceed to offboarding** or **resolve blockers first**.

   Send after approval. Done when it is sent.
6. **Update the pipeline** stage to "Exit preparation". Done when it has changed.

## Output format

```
Exit readiness: <Business>   Target exit: <date>   Reason: <reason>

KPI trend: <improving / declining / flat>; open corrective actions: <count>
Legal and compliance blockers: <count>; <list>
Exit interview: <date>
Equity discussion: started with <owner> on <date>
Recommendation: Proceed to offboarding / Resolve blockers first

| Step | Status |
|---|---|
| KPI audit saved | Done / Open |
| Legal and compliance checklist saved | |
| Exit interview scheduled | |
| Equity owner notified | |
| RM briefed | |
| Pipeline updated | |
```

## Quality checks

- The recommendation is "Resolve blockers first" whenever any legal item is open.
- Every open item has an owner.
- Nothing is sent to the partner without the user's approval.

## Pitfalls

- **Starting offboarding with legal blockers open.** Do not move to offboarding until every
  legal blocker from step 2 is resolved.
- **Exiting during an open corrective action.** If the audit shows corrective actions still open,
  flag it to the RM. The partner may need a fixed remediation period rather than an immediate close.
- **Leaving equity to the end.** Start the equity conversation as soon as the exit is likely. It
  takes the longest.
- **Legal advice.** Exit terms, equity transfers and contract moves need your counsel's review.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
