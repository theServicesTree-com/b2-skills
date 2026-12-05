---
name: cv-vs-jd-evaluation
description: Evaluates a CV strictly against a job description, giving a fit score out of 10, matched strengths with the evidence for each, gaps and risks rated by severity, and a clear Proceed, Hold or Reject recommendation with suggested interview focus areas. Use when someone says "evaluate this CV", "does this candidate fit the JD", "screen this resume", "score this applicant" or "should we interview them".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-ops
---

# CV vs JD Evaluation

Screening goes wrong when the reviewer reacts to a CV's polish, an employer's brand or a
familiar university instead of the job's requirements. This skill reads the CV only against
the JD. Each requirement gets the evidence the CV offers, or the lack of it, and the score
follows from that table. The aim is a decision you can explain to the hiring manager and defend
to the candidate.

## When to use

- First-pass screening of applicants for an open role.
- A second opinion on a borderline candidate.
- Standardising screening across several recruiters.

## Inputs

| Input | Required | Notes |
|---|---|---|
| Job description | Yes | Must-haves and nice-to-haves separated. If not, ask which is which. |
| CV | Yes | Text or a readable file. |
| Screening notes | No | Phone-screen answers, notice period, salary expectation. |

## Outputs

A one-page evaluation in the format below.

## Steps

1. **List the requirements.** Pull every must-have and nice-to-have from the JD into a table.
   Done when each requirement is one testable line.
2. **Find the evidence.** For each requirement, quote or paraphrase the specific CV line that
   supports it: role, project, duration, outcome. Rate the match:
   - **Strong**: directly shown, with enough duration or depth for the level.
   - **Partial**: related or shorter than required.
   - **Weak / none**: claimed without context, or absent.

   Done when every requirement has a rating and a cited line or "not shown".
3. **List gaps and risks.** Include missing must-haves, short tenures in a row, unexplained
   breaks over six months (as a question, not a judgement), a level mismatch, and claims with
   no supporting detail. Rate each High, Medium or Low, and say whether training or onboarding
   could close it. Done when every High gap is stated plainly.
4. **Score out of 10.** Use this guide.

   | Score | Meaning |
   |---|---|
   | 9-10 | All must-haves Strong; most nice-to-haves present. |
   | 7-8 | All must-haves at least Partial, most Strong; no High gaps that can't be fixed. |
   | 5-6 | One must-have Weak, or one High gap that onboarding could close. |
   | 3-4 | Two or more must-haves Weak. |
   | 0-2 | Wrong profile for the role. |

   Done when the score matches the table in step 2.
5. **Recommend.**
   - **Proceed** (7+): move to interview.
   - **Hold** (5-6): keep warm; interview only if the pipeline is thin.
   - **Reject** (below 5): send a courteous decline.

   Add two or three interview focus areas that would confirm the Partial matches or test the
   main risk. Done when the rationale cites evidence, not impressions.

## Output format

```
Role: <title>   Candidate: <name or reference>   Date: <date>

Fit score: <N> / 10

Matched strengths
| JD requirement | Evidence in CV | Match |
|---|---|---|
| <requirement> | <CV line> | Strong / Partial / Weak |

Gaps and risks
| Gap | Severity | Can it be closed? |
|---|---|---|
| <gap> | High / Medium / Low | Yes / No |

Recommendation: Proceed / Hold / Reject
Rationale: <2-3 sentences, evidence-based>
Interview focus: <area 1>; <area 2>
```

## Quality checks

- Every rating points to a CV line or says "not shown".
- No scoring on name, gender, age, nationality, photo, marital status, university prestige or
  employer brand. If the CV shows protected characteristics, ignore them and do not mention them.
- Career breaks become interview questions, not deductions.
- The recommendation matches the score bands.

## Pitfalls

- **Keyword matching.** A skill in a list is not evidence. Look for where it was used and for how long.
- **Penalising non-standard paths.** A strong freelancer or open-source track record can meet a
  "years in industry" requirement. Rate the substance.
- **Over-reading seniority from titles.** Titles inflate differently across companies. Use scope
  instead: team size, budget, systems owned.

## Related skills

- [candidate-shortlist-comparison](../candidate-shortlist-comparison/SKILL.md) ranks the
  candidates who scored Proceed.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
