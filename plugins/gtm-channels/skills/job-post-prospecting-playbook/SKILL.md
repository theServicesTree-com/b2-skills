---
name: job-post-prospecting-playbook
description: Turns open job postings into sales conversations for a services firm. Maps service lines to job titles, watches job boards, finds the hiring manager rather than HR, and pitches the outcome as a contractor, team or fixed project instead of a hire. Use when someone says "pitch companies that are hiring", "use job posts as leads", "staff augmentation outreach", "they're hiring for what we do", or "job board prospecting".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: gtm-channels
---

# Job-Post Prospecting Playbook

A job post is a buying signal with a budget attached: the company has already decided the work needs
doing. Instead of applying as a candidate, pitch the outcome as a service (a contractor, a team, a
fixed-scope project) to the hiring manager who owns the problem. It is a **finite list**: the postings
open right now. It suits staff augmentation and project services best, where a posting maps directly to
work you already deliver.

## When to use

- You sell staff augmentation, outsourced functions or project services.
- A posting maps to work you already deliver.
- Hiring managers hold the budget.

## Inputs

- Your service lines and the job titles each can replace or cover.
- Access to job boards or job-search alerts.
- A people-data source to find hiring managers, and a CRM.
- A campaign record.

## Outputs

- A shortlist of live postings at ICP companies.
- Hiring managers identified and added to the campaign.
- Pitches sent (after approval), replies and scoping calls logged, wins attributed.
- The three-record close for every run.

## Steps

1. **Map services to job titles.** For each service line, list the roles it can deliver, including
   adjacent titles ("bookkeeper", "accounts assistant", "AP clerk").
   *Done when:* a title list per service exists.
2. **Watch the boards.** Set alerts on the job boards your ICP uses for each title. Shortlist postings
   where the company fits the ICP (size, sector, geography). Skip postings that explicitly say no agencies
   unless you have a genuinely different offer.
   *Done when:* this week's shortlist is in the campaign with `postings_found` counted.
3. **Find the hiring manager, not HR.** HR screens candidates; the hiring manager buys outcomes. Use
   LinkedIn and a people-data source to find the person who owns the problem. Add them to the campaign
   list.
4. **Pitch the service, not a CV.** Reference the posting, offer the outcome faster and with less risk
   than a hire, and ask for a 15-minute call. Keep it under 100 words. Show each draft to the user before
   it is sent.
5. **Follow up once** after 3–4 working days, then stop.
6. **Scope and close** like any inbound lead: a scoping call, then a proposal. Each opportunity is a CRM
   deal.
7. **Close the run** with the three records below.

### Pitch template

> Subject: Your [role] opening at [company]
>
> Hi [first name], I saw [company] is hiring a [role]. While you search, we can cover that work with an
> experienced team that starts next week, and you can stop the day your hire lands. Most hires for this
> role take months to find and ramp; we're productive in week one. Worth a 15-minute call?

Follow-up:
> Hi [first name], if you've filled the role, congratulations. If not, the offer stands.

## Measure it

Close every run with three records:

1. **CRM.** Every hiring manager pitched is a contact linked to this campaign; every opportunity a deal.
2. **Counts.** The raw input numbers below, recorded against this playbook in your campaign tracker.
   Never record a rate; rates are derived from counts. If the campaign runs several playbooks, record
   against this one explicitly.
3. **Run note.** One line on what this run did, plus optional bullets, in a run log with author and date.
   Keep it out of the campaign's hand-written notes field.

| Key | Meaning | Type |
|---|---|---|
| `postings_found` | ICP postings shortlisted | input |
| `pitches_sent` | Pitches sent to hiring managers | input |
| `replies` | Replies received | input |
| `scoping_calls` | Scoping calls held | input |
| `contracts_won` | Contracts won | input |
| `reply_rate` | `replies` ÷ `pitches_sent` | derived |
| `win_rate` | `contracts_won` ÷ `pitches_sent` | derived |

## Benchmarks

Starting assumptions. Replace with your own once two campaigns and 30 pitches exist.

- About 8% of pitches get a reply. Cost close to zero beyond data lookups.
- Work postings from the last 30 days; older ones are usually filled or frozen.

## Tools worth using

Job boards and alerts: LinkedIn Jobs, Indeed, Glassdoor, sector job boards. Job-data APIs such as Adzuna.
People data: Apollo, LinkedIn Sales Navigator.

## Pitfalls

- Applying as a candidate. You are selling an outcome, not a CV.
- Pitching HR or the recruiter.
- Misrepresenting what you are. Say clearly that you are a firm offering a service.
- Chasing every posting. Only ICP companies, only titles you can deliver.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
