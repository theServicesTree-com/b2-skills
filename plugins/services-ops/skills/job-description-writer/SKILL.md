---
name: job-description-writer
description: Turns a loose hiring request ("we need a senior backend dev") into a concise, market-aligned, unbiased job description with core responsibilities, must-have skills, experience level and success KPIs for the first six months. Built for IT and technical roles but works for any role. Use when someone says "write a JD", "create a job description", "we're hiring for", "turn this into a job spec" or "make this JD sourcing-ready".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-ops
---

# Job Description Writer

Most job descriptions fail in one of two ways. They list fifteen "requirements" that nobody
meets, or they describe the company instead of the job. This skill writes a short JD that a
recruiter can source against and a candidate can self-select against. It has a handful of
must-haves that can be tested, and it says what success looks like after six months. The
six-month KPIs do double duty: they later become the probation goals.

## When to use

- A hiring manager has a role in mind but only a sentence or two of description.
- An old JD needs tightening before it goes on job boards.
- You need consistent JDs across several similar roles.

## Inputs

| Input | Required | Notes |
|---|---|---|
| Role title | Yes | As the hiring manager says it. You may suggest a market-standard title. |
| Level | Yes | Junior, Mid, Senior or Lead. |
| What the person will actually do | Yes | Even a few bullet points. Ask if missing. |
| Team and reporting line | No | Who they report to, team size. |
| Location and work mode | No | City; onsite, remote or hybrid. |
| Tech stack or tools | No | For technical roles. |
| Compensation range | No | Include it if the business allows; it improves response quality. |

## Outputs

A job description in the template below, ready to post or hand to a recruiter.

## Steps

1. **Intake.** Confirm title, level and the three to five things the person will spend most of
   their time on. If the request is vague, ask: "What will this person have delivered in six
   months if they are great?" Done when you can state the role's purpose in one sentence.
2. **Set the level.** Map level to experience as a starting assumption: Junior 1-2 years,
   Mid 2-4, Senior 5-7, Lead 8+. Adjust for the market. Done when level and experience agree.
3. **Write five to seven responsibilities.** Each starts with a verb and describes an outcome,
   not an activity ("Own the release pipeline", not "Work on DevOps tasks"). Done when none of
   them overlap.
4. **Pick three to five must-have skills.** Each must be specific and testable in an interview
   or test ("3+ years of production PostgreSQL, including query tuning"). Move everything else
   to nice-to-have. Done when a recruiter could screen a CV against the must-haves in a minute.
5. **Write the six-month success KPIs.** Two to four measurable outcomes with targets. Done when
   each KPI has a number or a clear yes/no test.
6. **Run a bias pass.** Remove gendered words, age proxies ("young", "digital native"), degree
   requirements the work does not need, and culture-fit language that excludes people. Use
   plain words instead of "rockstar", "ninja" or "guru". Done when every requirement is tied to
   the work.
7. **Keep it short.** Aim for 300-450 words. Done when it fits on one screen.

## Output format

```
Role: <title>
Level: <Junior / Mid / Senior / Lead>   Location: <city / remote>   Date: <date>

About the role
<2-3 sentences: what the role is for and the impact it has>

Core responsibilities
- <outcome-led responsibility>
- ...

Must-have skills
- <specific, testable skill>
- ...

Nice to have
- <skill>

Success in the first 6 months
| KPI | Target |
|---|---|
| <KPI> | <target> |

What we offer
<compensation range if allowed, benefits, how the team works>
```

## Quality checks

- No more than five must-haves.
- Every must-have can be checked in a CV, an interview or a work sample.
- No invented benefits, perks or salary figures. Mark unknowns `[needs confirmation]`.
- The title matches what candidates search for, not only the internal title.

## Pitfalls

- **Wish-list requirements.** Each extra must-have shrinks the pool and puts off the qualified
  candidates who read requirements literally.
- **Vague KPIs.** "Contribute to team success" cannot be measured. "Ship the billing migration
  with zero data loss by month 4" can.
- **Copying a competitor's JD.** Use it to check the market, then write your own.

## Related skills

- [cv-vs-jd-evaluation](../cv-vs-jd-evaluation/SKILL.md) scores applicants against this JD.
- [job-posting-campaign](../job-posting-campaign/SKILL.md) takes the JD to market.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
