---
name: candidate-shortlist-comparison
description: Compares shortlisted candidates for a role side by side on technical fit, culture fit, experience and hiring risk, ranks them with rationale, and recommends the best hire for immediate delivery versus long-term growth, plus a fallback if the first choice declines. Use when someone says "compare the shortlist", "who should we hire", "rank these candidates", "final-round comparison" or "pick between these finalists".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-ops
---

# Candidate Shortlist Comparison

By the final round, every candidate on the shortlist can do the job. The choice is which one is
the safest bet now and which one will grow furthest. This skill puts the finalists on one
scorecard, scores risk on its own axis instead of hiding it in an average, and makes the
"deliver now vs grow later" trade-off explicit. It also names a fallback, so a declined offer
does not restart the search.

## When to use

- Two or more candidates have passed screening and interviews for the same role.
- A hiring manager wants a written recommendation before making an offer.
- Panel interviewers disagree and need a common frame.

## Inputs

| Input | Required | Notes |
|---|---|---|
| Job description | Yes | Including the six-month success KPIs if they exist. |
| Shortlisted candidates | Yes | CVs plus any screening or interview notes and scores. |
| Hiring priority | No | "Need someone productive in two weeks" vs "building for the next three years". Ask if unknown. |
| Constraints | No | Budget band, notice period limits, location. |

## Outputs

A comparison scorecard, a top recommendation with its main risk and how to reduce it, an
alternative if the first choice declines, and final-round questions aimed at the remaining gaps.

## Steps

1. **Confirm the hiring priority.** Immediate delivery or long-term growth. Done when it is
   stated; it decides the tie-breaks in step 4.
2. **Score each candidate 1-5 on four axes**, citing evidence from CVs and interview notes.

   | Axis | 5 means | 1 means |
   |---|---|---|
   | Technical fit | Meets every must-have, Strong evidence | Misses must-haves |
   | Culture and team fit | Clear evidence of working the way this team works (ownership, communication, pace) | Clear conflicts with how the team works |
   | Experience | Has done this exact job at this scale | Adjacent experience only |
   | Risk (reverse-scored) | Low risk: stable history, notice and salary fit, references clean | High risk: counter-offer likely, long notice, salary gap, unverified claims |

   Done when every cell has a score and a short reason.
3. **Total and rank.** Total = sum of the four axes (maximum 20). Rank by total. Done when the
   ranking is visible.
4. **Apply the priority.** For immediate delivery, break ties on Experience, then Risk. For
   long-term growth, break ties on learning speed shown in the CV, then Culture fit. If the
   priority overturns the raw ranking, say so and say why. Done when the top pick follows from
   the evidence plus the stated priority.
5. **Write the recommendation.** Name the recommended hire, two or three sentences on why them
   over the others, their main risk, and a concrete way to reduce it (reference check focus,
   probation goal, onboarding support). Done when the risk has a named mitigation.
6. **Name the alternative.** Who to offer if the first choice declines, and what you would give
   up. Done when the fallback is explicit.
7. **Write final-round questions.** One or two per remaining gap, aimed at the specific
   candidate. Done when every High or Medium gap has a question.

## Output format

```
Role: <title>   Shortlisted: <N>   Priority: <immediate delivery / long-term growth>   Date: <date>

| Candidate | Technical (1-5) | Culture (1-5) | Experience (1-5) | Risk, reversed (1-5) | Total /20 | Rank |
|---|---|---|---|---|---|---|

Recommended hire: <name>
Why: <2-3 sentences>
Main risk: <risk>; mitigation: <action>

If declined: <name>; trade-off: <what you give up>

Final-round questions
1. <question aimed at a specific gap>
2. <question>
```

## Quality checks

- Every score has a reason that points to evidence.
- Risk is scored separately and never averaged away.
- Protected characteristics play no part in any score.
- If two candidates are within one point, the write-up says it is a close call.

## Pitfalls

- **Recency bias.** The last candidate interviewed often feels strongest. Score from notes, not memory.
- **"Culture fit" as cover for sameness.** Score observable working behaviours only.
- **Ignoring offer risk.** A brilliant candidate with a likely counter-offer and a three-month
  notice period may be the wrong choice for an urgent role.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
