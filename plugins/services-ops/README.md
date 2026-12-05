# Services Ops

Running a services firm: hiring (JDs, CV evaluation, shortlisting, HR letters, HR health check) and governance (scouting acquisition targets, deal close, exit prep, backlog value scoring).

Running the firm: hiring well (job descriptions, CV evaluation, shortlists, HR letters, performance reviews, an HR health check) and governing a portfolio (scouting acquisition targets, closing a deal, preparing an exit, ranking a backlog by business value).

## Install

```bash
/plugin marketplace add theServicesTree-com/b2-skills
/plugin install services-ops@b2-skills
```

Or copy any skill folder into `~/.claude/skills/`, or upload it as a zip in Claude's Skills settings.

## Skills (13)

| Skill | What it does |
|---|---|
| [`acquisition-target-scouting`](skills/acquisition-target-scouting/SKILL.md) | Qualifies a founder-led services business as a partnership or acquisition target at the top of the funnel. Captures a profile, applies hard disqualifiers, runs a structured founder interview, notes character signals, and returns Pass, Conditional or Disqualify with a recommended track (build-stage incubation or post-revenue acceleration) and a logged next action. |
| [`backlog-value-scoring`](skills/backlog-value-scoring/SKILL.md) | Estimates a rough annual-dollar value band for each backlog task, using value = task base (scope tier) x reach weight (how many businesses it lifts), so a board can be sorted by impact instead of only by gut-feel priority. Works for a single task or a whole board, explains every score, and is deliberately coarse. |
| [`candidate-shortlist-comparison`](skills/candidate-shortlist-comparison/SKILL.md) | Compares shortlisted candidates for a role side by side on technical fit, culture fit, experience and hiring risk, ranks them with rationale, and recommends the best hire for immediate delivery versus long-term growth, plus a fallback if the first choice declines. |
| [`cv-vs-jd-evaluation`](skills/cv-vs-jd-evaluation/SKILL.md) | Evaluates a CV strictly against a job description, giving a fit score out of 10, matched strengths with the evidence for each, gaps and risks rated by severity, and a clear Proceed, Hold or Reject recommendation with suggested interview focus areas. |
| [`deal-close-checklist`](skills/deal-close-checklist/SKILL.md) | Runs the close of a partnership or joint-venture deal with a founder-led business after investment-committee approval. Covers the conflict-of-interest review against your portfolio, the exempted-accounts list, a ground-rules walkthrough, enrolment in the onboarding programme, and scheduling the signing for the end of onboarding week one, not day one. |
| [`employee-performance-review`](skills/employee-performance-review/SKILL.md) | Prepares a performance-review pack for one employee or a whole team, using a weighted six-dimension rubric with score bands that map to clear actions (increment, renewal, improvement plan, PIP). Flags upcoming probation reviews. |
| [`exit-readiness-review`](skills/exit-readiness-review/SKILL.md) | Prepares a clean exit from a portfolio company or partnership before offboarding starts. Runs a final KPI audit, lists open legal and compliance items, schedules an exit interview, starts the equity discussion with whoever owns the cap table, and briefs the relationship manager with a go or resolve-blockers-first call. |
| [`hr-health-check`](skills/hr-health-check/SKILL.md) | Runs a quarterly HR health check on a business across nine dimensions (headcount, attrition, open roles, recruitment funnel, compliance, performance cycle, leave, key-person risk, wellness), rates each Green, Amber or Red, and ends with the three most urgent actions. |
| [`hr-letter-generator`](skills/hr-letter-generator/SKILL.md) | Drafts standard HR letters from reusable templates (offer, internship, confirmation of employment, experience, and employment verification for banks or visas), filling in the employee's details and leaving company details as placeholders for HR to review. |
| [`job-description-writer`](skills/job-description-writer/SKILL.md) | Turns a loose hiring request ("we need a senior backend dev") into a concise, market-aligned, unbiased job description with core responsibilities, must-have skills, experience level and success KPIs for the first six months. Built for IT and technical roles but works for any role. |
| [`job-posting-campaign`](skills/job-posting-campaign/SKILL.md) | Takes a new job opening to market in one reviewed pass. Interviews the job poster for the essentials, writes a JD brief, briefs a square job-post graphic, drafts LinkedIn copy and community-group posts, matches past candidates from your database and drafts a personal email to each, then sends a summary with a referral ask to the job poster. Nothing goes out until approved. |
| [`recruiter-performance-review`](skills/recruiter-performance-review/SKILL.md) | Assesses a recruiter's performance over a period using time-to-hire, submission-to-interview rate, interview-to-offer rate, offer acceptance and hiring-manager satisfaction, rated Green, Amber or Red against targets, with an overall rating and two or three specific improvement actions. |
| [`recruitment-process-flowchart`](skills/recruitment-process-flowchart/SKILL.md) | Maps a recruitment process as a clean vertical flowchart (SVG plus a standalone, printable HTML file) and supplies a proven eight-step default process, from opening a ticket to submitting a shortlist, with two outputs, a screened-candidate report and a turnaround-time report. |

---
Part of the [B² skills collection](../../README.md) by [TheServicesTree.com](https://theservicestree.com). Licensed [CC BY 4.0](../../LICENSE).
