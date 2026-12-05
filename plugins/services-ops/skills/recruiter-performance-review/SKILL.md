---
name: recruiter-performance-review
description: Assesses a recruiter's performance over a period using time-to-hire, submission-to-interview rate, interview-to-offer rate, offer acceptance and hiring-manager satisfaction, rated Green, Amber or Red against targets, with an overall rating and two or three specific improvement actions. Use when someone says "evaluate recruiter performance", "how is our recruiter doing", "recruitment team scorecard" or "review hiring effectiveness".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-ops
---

# Recruiter Performance Review

A recruiter's job is to put the right people in front of hiring managers quickly, and to close
them. Activity counts (calls made, CVs sent) say little about that. This skill rates the
recruiter on funnel conversion and speed, worked out from raw counts, plus the hiring manager's
own view of quality. It ends with no more than three things to change.

## When to use

- A monthly or quarterly review of an in-house recruiter or recruiting partner.
- A hiring manager complains about candidate quality or speed, and you want facts.
- Comparing recruiters working on similar roles.

## Inputs

Log raw counts for the period. Rates are worked out from them.

| Input | Key | Notes |
|---|---|---|
| Roles worked | `roles_worked` | Open requisitions assigned. |
| Candidates submitted | `submitted` | Sent to hiring managers. |
| Candidates interviewed | `interviewed` | Of those submitted. |
| Offers made | `offers` | |
| Offers accepted | `accepted` | |
| Days to hire, per filled role | `days_to_hire[]` | Role approved to offer accepted. |
| Hiring-manager ratings | `hm_ratings[]` | 1-5, one per filled role or per month. |
| Period | | Date range. |

## Outputs

A scorecard with targets, actual values and a Green, Amber or Red rating for each metric; an
overall rating out of 5; two or three improvement actions; and the strengths to keep.

## Measure it

| Key | Meaning | Input or derived |
|---|---|---|
| `time_to_hire` | Median of `days_to_hire[]` | Derived |
| `submit_to_interview` | `interviewed / submitted` | Derived |
| `interview_to_offer` | `offers / interviewed` | Derived |
| `offer_acceptance` | `accepted / offers` | Derived |
| `hm_satisfaction` | Mean of `hm_ratings[]` | Derived |

## Benchmarks

Starting assumptions only. Set your own after two or three periods of data, and per role type.
Senior technical roles run slower than volume roles.

| Metric | Green | Amber | Red |
|---|---|---|---|
| Time-to-hire (days) | 30 or less | 31-45 | Over 45 |
| Submission-to-interview | 50% or more | 30-49% | Under 30% |
| Interview-to-offer | 25% or more | 15-24% | Under 15% |
| Offer acceptance | 80% or more | 60-79% | Under 60% |
| Hiring-manager satisfaction | 4.0 or more | 3.0-3.9 | Under 3.0 |

## Steps

1. **Collect the counts** for the period. Done when each input has a number, or "not tracked".
2. **Work out the rates** using the Measure it table. Use the median for time-to-hire, so one
   stuck role does not distort it. Done when each metric has an actual value.
3. **Rate each metric** Green, Amber or Red against the targets. Done when each row is rated.
4. **Find the bottleneck.** The lowest-converting stage tells you where to coach:
   - Low submit-to-interview: the recruiter misreads the brief. Coach on intake and screening.
   - Low interview-to-offer: candidates look right on paper but fail interviews. Coach on deeper
     screening, or fix a mis-specified JD.
   - Low offer acceptance: closing, salary calibration or candidate experience.
   - Slow time-to-hire: sourcing reach, or the hiring manager's own delays. Check before blaming
     the recruiter.

   Done when you can name one primary bottleneck.
5. **Give an overall rating** out of 5: start at 5, subtract 1 for each Red and 0.5 for each
   Amber, with a floor of 1. Done when the rating follows from the table.
6. **Write two or three improvement actions.** Each one specific and time-bound, and aimed at
   the bottleneck. Add one or two strengths to keep. Done when each action has a date.

## Output format

```
Recruiter: <name>   Period: <dates>   Date: <date>

| Metric | Target | Actual | Rating |
|---|---|---|---|
| Time-to-hire (days) | | | Green/Amber/Red |
| Submission-to-interview | | | |
| Interview-to-offer | | | |
| Offer acceptance | | | |
| Hiring-manager satisfaction | | | |

Overall: <N> / 5
Primary bottleneck: <stage and likely cause>

Improvement actions
1. <action>, by <date>
2. <action>, by <date>

Strengths to keep
- <strength>
```

## Pitfalls

- **Small numbers.** With fewer than five offers in the period, rates are noise. Say so and look
  at the trend over a longer window.
- **Blaming the recruiter for slow managers.** Split time-to-hire into time waiting for the
  hiring manager and time sourcing before drawing conclusions.
- **Recording rates instead of counts.** Always store the counts. Rates can be recalculated;
  counts cannot be recovered from rates.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
