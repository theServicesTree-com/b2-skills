---
name: employee-performance-review
description: Prepares a performance-review pack for one employee or a whole team, using a weighted six-dimension rubric with score bands that map to clear actions (increment, renewal, improvement plan, PIP). Flags upcoming probation reviews. Use when someone says "run the performance review", "start the appraisal cycle", "generate an appraisal pack", "semi-annual review" or "who is due a probation review".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-ops
---

# Employee Performance Review

A review form is only fair if everyone is scored on the same dimensions with the same weights, and
if each score band leads to a known action. This skill builds that pack: one review form per
employee with the rubric already laid out, plus a cycle summary and a probation watch-list. The
agent prepares the structure. The manager does the scoring, because the manager has the evidence.

## When to use

- A semi-annual or annual review cycle is starting.
- A single employee needs an appraisal (promotion case, contract renewal, concern raised).
- You want to know whose probation ends soon.

## Inputs

| Input | Required | Notes |
|---|---|---|
| Business or team name | Yes | Scopes the employee list. |
| Review cycle | Yes | Semi-annual or annual. |
| Review period | No | For example "Jan-Jun". Defaults to the current half-year. |
| Employee names | No | Leave blank to cover all active employees. |
| Employee list | Yes | Name, role, manager, start date, probation end date. |
| Existing KPI scorecards | No | Goal and KPI results for the period, if tracked. |

## Outputs

- One review form per employee, named `Performance Review - <Employee> - <Period>`.
- A cycle summary table: employee, form created, band, action.
- A probation watch-list: anyone whose probation ends within 30 days.
- Optionally, a draft email to the business's HR contact with the pack.

## The rubric

| Dimension | Weight | What the manager scores |
|---|---|---|
| Goal achievement | 30% | Share of agreed goals met this period. |
| Quality of work | 20% | Below, meets or exceeds the standard for the role. |
| Collaboration and communication | 15% | Peer and manager input. |
| Initiative and ownership | 15% | Proactive work beyond the job description. |
| Values and culture | 10% | Behaviour against the business's stated values. |
| Attendance and punctuality | 10% | Leave record and late arrivals. |

Each dimension is scored 1 to 5. Weighted total = sum of (score x weight). Convert it to a
percentage of the maximum (5.0 = 100%).

| Band | Range | Recommended action |
|---|---|---|
| Exceeds expectations | 85-100% | Eligible for a promotion or increment discussion. |
| Meets expectations | 70-84% | Standard renewal. |
| Partially meets | 55-69% | Verbal warning and a 90-day improvement plan. |
| Does not meet | Below 55% | Formal PIP or exit discussion. |

## Steps

1. **Build the employee list.** Use the named employees, or every active employee in scope.
   Done when each person has a name, role, manager and start date.
2. **Pull existing evidence.** Attach any KPI scorecards or goal records for the period to each
   form, in the notes column. Done when each form shows what evidence exists, or "none on file".
3. **Create one review form per employee** using the template below. Fill in the employee details,
   period and reviewer. **Leave every score cell blank.** Done when one form exists per employee.
4. **Check probation dates.** List anyone whose probation ends within 30 days as
   "Probation review due: <name>, ends <date>". Done when the watch-list is complete, even if empty.
5. **Produce the cycle summary.** One row per employee, band "Pending" until the manager returns
   the form. Done when the summary row count equals the number of forms.
6. **Send the pack (only if asked).** Draft an email to the HR contact: subject
   `Performance Review Pack - <Period> - <Business>`, with the number of employees covered, the
   list of forms, and instructions for completing and returning them. Show the draft and get a
   yes before sending.
7. **When forms come back,** compute the weighted totals, set the band, and update the summary.
   Anyone in "Partially meets" or "Does not meet" gets a separate improvement-plan or PIP
   document. Do not put it inside the review form.

## Review form template

```
Performance Review: <Employee name>
Business: <name>   Period: <period>   Reviewer: <manager or TBC>   Review date: <date>

| Dimension | Weight | Score (1-5) | Weighted | Notes / evidence |
|---|---|---|---|---|
| Goal achievement | 30% | | | |
| Quality of work | 20% | | | |
| Collaboration and communication | 15% | | | |
| Initiative and ownership | 15% | | | |
| Values and culture | 10% | | | |
| Attendance and punctuality | 10% | | | |
| Total | 100% | | /5 | |

Overall band: [ ] Exceeds  [ ] Meets  [ ] Partially meets  [ ] Does not meet

Summary comments:

Recommended action:
[ ] Standard renewal  [ ] Increment eligible  [ ] 90-day improvement plan  [ ] PIP  [ ] Exit discussion

Reviewer sign-off: ____________  Date: ______
Employee acknowledgement: ____________  Date: ______
```

## Quality checks

- No score is filled in by the agent. Scores come from the manager.
- Weights add to 100%.
- Every "Partially meets" or "Does not meet" result has a dated follow-up document.
- The employee signs to acknowledge the review, not to agree with it. Say so on the form if your
  culture needs it.

## Pitfalls

- **Scoring without evidence.** Ask the manager for one example per dimension in the notes column.
- **Skipping the health check.** Run [hr-health-check](../hr-health-check/SKILL.md) first, so
  attrition and compliance risks are on the review agenda.
- **Mixing PIPs into review forms.** A PIP is a separate document with its own goals and dates.
- **Local law.** Warning, PIP and exit steps must follow local employment law and your own
  contracts. Have local counsel review the process before you first use it.

## Cadence

Semi-annual: January (covers July-December) and July (covers January-June). Annual: once a year
at a fixed month. These are starting assumptions; align them to your financial year.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
