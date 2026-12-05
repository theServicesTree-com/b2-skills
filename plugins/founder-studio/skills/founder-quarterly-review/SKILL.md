---
name: founder-quarterly-review
description: Runs a quarterly progress review of a founder in a venture-building, incubator or accelerator programme — red/amber/green across five dimensions (programme progress, PMF validation, revenue and pipeline, advisory engagement, operational readiness), highlights, concerns and the top three actions for next quarter, compared with last quarter. Use when an advisor says "quarterly review for [founder]", "run the founder review", or "how is [founder] progressing?".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: founder-studio
---

# Founder Quarterly Review

A one-page, evidence-based check on whether a founder in your programme is moving. It reads the founder's own records — trackers, logs, experiments, KPIs, risks — scores five dimensions red, amber or green, and ends with three actions for next quarter. It compares against last quarter so drift is visible, and it is honest about stage: a solo founder six weeks in is not judged on revenue.

## When to use

- Every quarter, for every founder in an active programme.
- Before a stage-progression or funding decision on a founder.
- When an advisor senses a founder has stalled and wants the facts.

## Inputs

| Input | Required | Notes |
|---|---|---|
| Founder name | Yes | |
| Quarter | No | Defaults to the current quarter. Use the programme's own fiscal calendar |
| Founder's stage | Yes | E.g. solo / small team / scaling. Sets what "on track" means |
| Save report | No | Defaults to yes |

Records to read, where they exist (ask the user where they live; skip any that don't exist and say so):

| Record | What to extract |
|---|---|
| Programme or bootcamp progress tracker | Sessions completed, last session date, deliverables produced |
| Coaching or advisory log | 1:1 sessions attended this quarter vs scheduled, homework completed |
| PMF experiments log | Experiments run, hypotheses, results |
| Customer interview log | Interviews completed this quarter, with whom |
| KPI scorecard | Current metrics vs targets |
| Risk register | Open risks and their status |
| Last quarter's review | The prior RAG scores and actions, for comparison |
| Curriculum or lesson tracker | Lessons completed, current stage |

## Outputs

- A Quarterly Founder Review document (layout below), saved where the user keeps founder records.
- A new trend row appended to the founder's KPI scorecard, if one exists (ask first).
- New risks added to the founder's risk register, if any were found (ask first).
- If the overall status is red, a **draft** notification to the programme lead. Send only after the user confirms.

## Steps

### 1. Load the founder's context

Read every record above that exists. Note which are missing — a missing log is itself a finding.

Done when you can state, with dates, what the founder did this quarter.

### 2. Score each dimension

| Dimension | What to assess |
|---|---|
| Programme progress | Sessions completed against plan, deliverables produced, quality of outputs |
| PMF validation | Customer interviews done, hypotheses tested, strength of market signal |
| Revenue and pipeline | Revenue generated or qualified pipeline built since last review |
| Advisory engagement | 1:1 attendance, homework completed, curriculum progress |
| Operational readiness | Hires (if planned), systems set up, legal and compliance in order |

| Status | Meaning |
|---|---|
| Green | On track — no action needed |
| Amber | Progress made but gaps remain — monitor |
| Red | Stalled or regressing — intervention needed |

Starting thresholds (calibrate to your programme; they are assumptions, not standards):

| Dimension | Green | Amber | Red |
|---|---|---|---|
| Programme progress | At or ahead of plan | One or two sessions behind | Three or more behind, or no session this quarter |
| PMF validation | 10+ buyer interviews and at least one experiment with a paid or committed signal | Interviews done, no experiment with money or commitment | Under 5 interviews and no experiment |
| Revenue and pipeline | Revenue or qualified pipeline grew vs last quarter | Flat | Fell, or none where the stage expects it |
| Advisory engagement | 80%+ of scheduled 1:1s attended, homework done | 50–79% | Under 50%, or missed sessions without notice |
| Operational readiness | What the stage needs is in place | One gap with a plan | Gaps with no plan |

**Stage rule:** for a solo, pre-revenue founder, score Revenue and pipeline as **N/A** and weigh PMF validation and advisory engagement instead. For a deeper read of PMF from the founder's own deals, run [pmf-signal-scorecard](../pmf-signal-scorecard/SKILL.md) first and cite its verdict.

Every score cites the record it came from. Done when each dimension has a status and a one-line finding.

### 3. Compare with last quarter

For each dimension, note the change: improved / same / worse. Check whether last quarter's three actions were done.

### 4. Build the review document

```markdown
# Quarterly Founder Review — [Founder]
**Quarter:** [Q# YYYY] · **Reviewer:** [name] · **Date:** [today] · **Stage:** [stage]

## Progress scorecard
| Dimension | Status | Change vs last quarter | Key finding (with source) |
|---|---|---|---|
| Programme progress | | | |
| PMF validation | | | |
| Revenue and pipeline | | | |
| Advisory engagement | | | |
| Operational readiness | | | |

**Overall:** On track / Needs attention / Intervention required

## Last quarter's actions
| Action | Done? | Evidence |
|---|---|---|

## Highlights this quarter
- [2–3 bullets]

## Concerns
- [2–3 bullets]

## Top 3 actions for next quarter
1. [Most critical — owner, due date]
2. [Second]
3. [Third]

## Curriculum and programme status
- Stage: [n — label]
- Sessions: [n of total] · Last session: [date] · Next module: [name]
- Lessons completed: [n of total] · Status: [active / completed / paused]

## Records missing or out of date
- [list, or "none"]
```

Overall status: green if no reds and at most one amber; red if two or more reds; otherwise amber.

### 5. Update the KPI scorecard and risk register

With the user's OK, append this quarter's summary row to the KPI trend table and add any new risks (disengagement, PMF stall, cash) to the risk register.

### 6. Save and notify

Save the review next to the founder's other records as `quarterly-review-YYYY-Q#.md`. If overall status is red, draft a short note to the programme lead — subject "Founder review — intervention needed — [founder] — [quarter]", body: scorecard, top concerns, recommended actions — and send only when the user confirms.

## Quality checks

- Every status cites a record, a date or a number. No status rests on impression alone.
- Missing records are listed, not silently skipped.
- The three actions are specific, owned and dated — not "improve sales".
- Stage rule applied: no red on revenue for a founder whose stage does not expect revenue.

## Pitfalls

- **Grading effort instead of evidence.** A busy quarter with no buyer conversations is still amber or red on PMF.
- **Ignoring trend.** Two consecutive reds on the same dimension should escalate to whoever decides on the founder's stage or funding.
- **Surprising the founder.** Share the review with the founder before it goes to a committee; most reds are fixable once named.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
