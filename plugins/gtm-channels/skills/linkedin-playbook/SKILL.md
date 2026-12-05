---
name: linkedin-playbook
description: Runs the organic, founder-led LinkedIn motion as one pipeline - ICP, profile fix, a continuously topped-up target pool, fit-and-reply scoring, warm-up comments, connection requests, conversation-first messages and qualification into the CRM. Use when someone says "run LinkedIn outreach", "build a Sales Navigator list", "fix my LinkedIn profile for selling", "draft comments to warm up prospects", "write InMails", or "who should I message first on LinkedIn".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: gtm-channels
---

# LinkedIn Playbook

LinkedIn works as a single motion: ICP, profile, target pool, warm-up, outreach, content, qualified
conversations. Running the playbook means running every stage in order, not picking one. It is a
**renewable engine** bounded by how many people one founder can sensibly talk to. The motion fails on
targeting long before it fails on copy, and the accept is not the win: a first message that pitches
converts worse than one that asks about their situation. Paid LinkedIn belongs in
[Performance](../performance-playbook/SKILL.md); posts belong in [Content](../content-playbook/SKILL.md).

## When to use

- Your buyers are active on LinkedIn.
- A founder or partner can be the face of the message.
- You want conversations before a pitch.

## Inputs

- The founder's LinkedIn profile, and access to their account for sending (by hand or a tool that stays
  within LinkedIn's limits and terms).
- An ICP, or the material to define one (client interviews, won deals, reviews).
- Sales Navigator or another people-data source, and a CRM.
- A campaign record.

## Outputs

- A written ICP with disqualifiers.
- An audited profile with a rewrite drafted for approval.
- A running target pool in the CRM, scored and ranked.
- Drafted comments, connection requests and messages, each approved before sending.
- Replies qualified into the CRM, and the three-record close for every run.

## Steps

1. **Define the ICP and the disqualifiers.** Role and seniority, company size, industry, geography, and
   the buying signal (a named system or process pain in their own words). Write down who is *not* a
   buyer. Keyword searches surface peers and competitors who sell the same thing: route them to a
   partner track (see [Partnerships](../partnerships-playbook/SKILL.md)), not the buyer track.
   *Done when:* a one-page ICP with explicit exclusions exists.
2. **Fix the profile first.** Every request sends the recipient to the profile; it is the landing page
   for the whole motion. Check, most damaging first:
   - Any "open to work" signal is off. It reads as a job seeker, not a business owner.
   - The headline says who you help and how, and matches the title on the current Experience entry.
   - The About section opens with the buyer's outcome and answers "why should I reply", not a list of
     credentials.
   - A Featured section pins one real case study.
   - The services list leads with what you actually sell now.
   - Strong recent posts are reflected in About and Featured, reframed as "what this means for you".
   Draft the rewrite and get approval before changing the live profile.
3. **Build the target pool, CRM first.** Query your CRM for existing contacts who match, and report how
   many already qualify. Only then search Sales Navigator or another source. Screen each new candidate:
   role match, company fit, active on LinkedIn recently (a dormant profile won't see you), geography, and
   whether they show up in relevant discussions. Dedupe on name plus company plus profile URL, not name
   alone. This is a running pool, not a capped "top 50" list; each run reports how many were already
   there, how many were added, and how many were rejected and why.
   Search tips: add exclusion keywords for peers; swap generic keywords for pain phrases ("manual
   process", "spreadsheet", a named system); the smallest headcount band is usually the noisiest. Save the
   search and re-run it weekly.
4. **Score and rank.** Score each prospect on two separate axes, then combine:
   - **Fit** — role and seniority, company fit, how they were sourced.
   - **Expected reply** — posted or commented in the last 7–14 days, engaged with your content or a
     target's content, warm mutual connections, overall activity.
   A perfect fit with a dormant profile should not outrank a good fit who is highly active. Show both
   scores beside the rank so a person can see why. Treat the signal list as editable: add signals as you
   learn what predicts a reply.
5. **Warm up with comments.** Each run, ask for the keywords and the engagement floor that counts as
   "high enough" (it varies by author size). Find recent posts that clear the bar, prioritising posts by
   people in the pool. Skip videos of daily life, certifications, promotions, anniversaries and personal
   posts. Read the post and its top comments, then draft one comment per post that adds an analytical
   point grounded in a sliver of your own experience. Never pitch, never "Great post!". Present the
   shortlist with drafts; post only what the user approves, item by item. Don't target the same person
   twice in a short window.
6. **Connect.** Send requests with no note, or a short non-pitching note if the hook is strong. Keep daily
   volume conservative. A restricted account ends the motion.
7. **Start a conversation within 24 hours of acceptance.** Under about 75 words: a specific hook only
   they could receive, one plain line on what you do, one question they can answer in the thread, then a
   small ask. Apply the name test: cover the name; if the message could go to anyone else, rewrite it.
   For a cold high-value target, a case-study-led InMail works: a subject naming their problem, their own
   point quoted back, a similar failure you fixed and the result, and one question.
   Every message is approved before it is sent.
8. **Qualify every reply.**

   | Score | Signal | Action |
   |---|---|---|
   | Hot | Strong fit and names a specific process or system pain; replied fast with detail | Book a call within 48 hours |
   | Warm | Strong fit, no pain named yet; replied but non-committal | Active nurture every 7 days with a matching case study |
   | Cool | Ambiguous fit, or possibly a partner | Passive nurture every 30 days, or a partner-track message |
   | Disqualify | Peer or competitor | Archive as a buyer; flag for partner outreach |

   Six months of nurture before writing anyone off.
9. **Post alongside outreach.** Prospects who check the profile should see a live feed. Reuse posts that
   already perform and add a "here's what this means for your business" close.
10. **Close the run** with the three records below.

## Measure it

Close every run with three records:

1. **CRM.** Every new conversation becomes a contact linked to this campaign, with its fit and reply
   scores.
2. **Counts.** The raw input numbers below, recorded against this playbook in your campaign tracker.
   Never record a rate; rates are derived from counts. If the campaign runs several playbooks, record
   against this one explicitly.
3. **Run note.** One line on what this run did, plus optional bullets, in a run log with author and date.
   Keep it out of the campaign's hand-written notes field.

| Key | Meaning | Type |
|---|---|---|
| `connection_requests_sent` | Connection requests sent | input |
| `connection_requests_accepted` | Requests accepted | input |
| `messages_sent` | First messages and InMails sent | input |
| `replies` | Replies received | input |
| `meetings_booked` | Meetings booked | input |
| `accept_rate` | `connection_requests_accepted` ÷ `connection_requests_sent` | derived |
| `reply_rate` | `replies` ÷ `messages_sent` | derived |

## Benchmarks

Starting assumptions. Replace with your own once two campaigns and 30 requests exist.

- Research-style, personalised requests: about 50% accepted; about 20% of accepted connections become a
  call.
- Organic LinkedIn posting: about 2% engagement at roughly $500 a month of effort and tooling.
- Paid LinkedIn (for comparison, run under Performance): about 0.5% response at roughly $2,000 a month.

## Tools worth using

LinkedIn Sales Navigator (lead search, saved searches), Apollo (people data), Happenstance (search across
your extended network). Use any automation only within LinkedIn's terms and daily limits.

## Pitfalls

- Starting outreach from a weak profile.
- Pitching in the first message.
- Treating everyone a keyword search returns as a buyer.
- Re-finding people already in your CRM because you searched externally first.
- Auto-posting comments or sending messages without a human approving the text.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
