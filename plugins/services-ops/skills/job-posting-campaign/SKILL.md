---
name: job-posting-campaign
description: Takes a new job opening to market in one reviewed pass. Interviews the job poster for the essentials, writes a JD brief, briefs a square job-post graphic, drafts LinkedIn copy and community-group posts, matches past candidates from your database and drafts a personal email to each, then sends a summary with a referral ask to the job poster. Nothing goes out until approved. Use when someone says "post a job", "new job opening", "we're hiring for" or "recruit for".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-ops
---

# Job Posting Campaign

A posted job reaches three audiences: people who already know you (past candidates), people in
the right communities, and people who see your social feed. Most teams only reach the third.
This skill reaches all three from one short intake. It shows every asset (image, post copy,
group messages, candidate emails, summary) in a single review before anything is sent. Candidate
emails go out slowly and are logged one at a time, so one bad address never derails the run and
deliverability stays healthy.

## When to use

- A role has been approved and needs to be advertised.
- You want to re-engage past applicants for a new opening.
- You run recruitment for several businesses and need a consistent posting routine.

## Inputs

Gathered in the intake interview (step 1). Ask follow-up questions until every required field is confirmed.

| Field | Required | Notes |
|---|---|---|
| Job poster's name and email | Yes | Receives the summary in step 7. |
| Job title | Yes | Title Case, market-standard wording. |
| Key skills | Yes | Three to five must-haves. |
| Seniority | Yes | Junior, Mid, Senior or Lead. |
| Location | Yes | City. |
| Work mode | Yes | Onsite, remote or hybrid. |
| Job type | Yes | Permanent or contract. |
| Job category | Yes | Decides which community groups get the post. |
| Salary band | No | Shown only if provided. |
| Internal context | No | Client or team context, used for personalisation and never published. |
| Application email | Yes | Where applicants reply. |

## Outputs

- A JD brief: a three-to-six-sentence narrative of the role.
- A 1080 x 1080 job-post graphic, or a brief for one.
- LinkedIn post copy.
- One post per relevant community group (WhatsApp, Slack, Telegram, forums).
- A personal email draft for each of 20-30 matched past candidates.
- A summary email to the job poster.
- After sending: sent and failed counts, with the reason for each failure.

## Steps

1. **Intake interview.** Ask for the fields above. Turn the answers into a **JD brief**: a short
   narrative paragraph a candidate would recognise as a real job description, not a keyword
   list. Done when every required field is confirmed and the brief reads as prose. If a full JD
   is needed, use [job-description-writer](../job-description-writer/SKILL.md).
2. **Job-post graphic.** Create a square 1080 x 1080 image with the image-generation or design
   tool available in your session, using your brand colours and fonts. Content: job title,
   experience line, location, work mode, application email. Map seniority to the experience
   line (starting assumptions; adjust to your market):

   | Seniority | Experience line |
   |---|---|
   | Junior | 1-2 years of experience |
   | Mid | 2-4 years of experience |
   | Senior | 5-7 years of experience |
   | Lead | 8+ years of experience |

   Done when the image is saved and the text on it is legible at phone size.
3. **Match past candidates.** Search your candidate database or applicant tracking system by
   title and skills. Keep only candidates already screened or shortlisted, and take the top 20-30
   by relevance. Note a one-line match reason for each. Done when each candidate has a reason
   and a valid email address.
4. **Draft the candidate email** for each match:

   ```
   Subject: <Job title> opportunity, <Location>

   Hi <First name>,

   We have a new opening that looks like a strong match for your background.

   Job title: <title>
   Location: <location>   Work mode: <mode>   Job type: <type>

   About the role:
   <JD brief>

   Key skills: <skill 1>, <skill 2>, <skill 3>
   <Salary band, if provided>

   To apply or confirm interest, reply to this email with your updated CV, or just reply to say
   you are interested and we will share the details and next steps.

   <Recruitment team name>
   ```

5. **Prepare the review package and stop.** Present everything together:
   - A. The graphic and a one-line description of it.
   - B. LinkedIn copy: a hook line, three bullets on the role, a call to action (apply link or
     "message us"), and three to six relevant hashtags.
   - C. A candidate table: name, stage, match reason, email preview.
   - D. One post per community group for this job category. Warn about any category with no
     groups configured.
   - E. A preview of the summary email.

   Wait for explicit approval. Default to keeping everything as drafts. Done when the user has
   approved, edited or rejected each part.
6. **Send, on approval only, in this order:**
   1. Candidate emails, one at a time, about 5 minutes apart. Log the result against the
      candidate record straight after each send ("JD email sent for <title>" or "failed:
      <error>"). Do not change the candidate's pipeline stage. If a send fails, log it and
      continue. Tell the user up front how long this takes: 20 candidates is about 95 minutes.
   2. Community group posts. Some groups reject images but accept text. Fall back to a text
      post rather than skipping the group, and record which groups refused both.
   3. The LinkedIn post, through your social scheduling tool. Report it as **scheduled**, not
      published, until you have seen it live.
   4. The summary email (step 7).
7. **Summary to the job poster** (cc your HR inbox if you have one):

   ```
   Subject: Job posted: <title>

   Hi <first name>,

   Your posting for <title> is live. Here is what has been done:

   Role: <title>, <location>, <job type>, <salary if provided>
   Skills: <list>
   Groups posted to: <list>
   Candidate outreach: <N> past candidates emailed (<sent> sent, <failed> failed)
   LinkedIn: scheduled; view it here: <link>

   One more thing: do you know anyone who might be a good fit, or who could share this opening
   in their network? Even one forward to the right person can make a big difference. Just reply
   with names or leads.
   ```

   Send it last, once the other actions are done or clearly under way.

## Measure it

Log raw counts per posting. Rates are worked out from them.

| Key | Meaning | Input or derived |
|---|---|---|
| `candidates_emailed` | Personal emails sent | Input |
| `emails_failed` | Sends that failed | Input |
| `candidate_replies` | Replies to the personal emails | Input |
| `groups_posted` | Community groups that accepted the post | Input |
| `applications` | Applications from all channels | Input |
| `referrals` | Names sent back by the job poster | Input |
| `reply_rate` | `candidate_replies / candidates_emailed` | Derived |

## Pitfalls

- **Bulk-blasting candidates.** Sending everything at once hurts deliverability and looks like
  spam. Keep the spacing.
- **Leaking client context.** Internal context personalises the match reasons. It never appears
  in public posts or candidate emails unless the client has agreed.
- **Sending from an address you're not allowed to use.** Check the sending identity first. If
  you have to fall back to another address, say so in the summary.
- **Treating "scheduled" as "published".** Confirm on the platform before reporting a post as live.
- **Stale group lists.** Keep the category-to-group mapping in one config file, owned by the
  recruiter, and review it monthly.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
