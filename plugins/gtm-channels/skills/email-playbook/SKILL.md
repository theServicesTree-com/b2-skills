---
name: email-playbook
description: Runs a cold outbound email campaign end to end. Sets up and warms secondary sending domains, picks an angle (the reason to reply), builds and verifies a lead list, writes a short personalised sequence, enforces send caps and a bounce kill switch, and leaves qualification to a human. Use when someone says "set up cold email", "run an outbound sequence", "email campaign to our ICP", "warm up mailboxes", or "why is our reply rate so low".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: gtm-channels
---

# Email Playbook

Cold email is a **renewable engine**: it sustains a monthly rate for as long as you fund it. What limits
it is rarely the size of the list. It is how much you can safely send per warmed domain, so you scale by
adding warmed domains, not by sending bigger blasts. It needs a defined ICP and a validated offer. If you
are still testing whether anyone wants the offer, run [Friends and Family](../friends-and-family-playbook/SKILL.md)
or [Content](../content-playbook/SKILL.md) first.

## When to use

- You can name the buyers and build a list of them.
- The deal size covers a multi-step sequence and the tooling.
- The offer has already been validated through another channel.

## Inputs

- The campaign's ICP, problem, outcome and offer, in one sentence each.
- Budget for secondary domains, mailboxes and a sending tool.
- Access to a data provider for prospect lists, and an email-verification service.
- A CRM with lifecycle stages (for example New Lead → Contacted → Qualified / Unqualified).

## Outputs

- Warmed sending mailboxes on domains separate from your main one.
- A verified, deduped lead list in the CRM, linked to the campaign.
- A short personalised sequence, approved by a human, running within caps.
- Replies qualified by a person, and the rest in nurture.
- The three-record close for every run.

## Steps

1. **Set up sending infrastructure.** Buy secondary domains that resemble your main one; never send cold
   email from your main domain. Set SPF, DKIM and DMARC. Create mailboxes and warm each one for **at least
   two weeks** before the first cold send. Skipping warm-up tanks deliverability for months.
   *Done when:* every mailbox shows a healthy warm-up history and passes an authentication check.
2. **Pick the angle.** The angle is the reason a prospect should reply. It decides who belongs on the
   list, so choose it before building the list.

   | Angle | Works when | Leads with |
   |---|---|---|
   | Copycat | The market has a visible leader that others envy | What the leader did, done for them |
   | Free testers | Pre-proof, or a new service line | A small, free, scoped pilot in exchange for honest feedback |
   | Value sales | The outcome is measurable | The cost of the problem in their terms, and the math |
   | As trainer | Teams need a new skill | A short practical workshop, no pitch |
   | As recruiter | The prospect is hiring for work you do | The role's output from next week, without the hire (see [Job-Post Prospecting](../job-post-prospecting-playbook/SKILL.md)) |
   | Bait | You have a strong lead magnet | A genuinely useful asset with no strings |
   | Productisation | Buyers fear open-ended projects | A fixed scope, fixed price, fixed timeline package |
   | Referral up the org chart | Large organisations | A question to a senior person: who owns this? The reply is a referral down |
   | Icebreaker | Buyers drown in formulaic sales email | One self-aware line about cold email, then a small ask |

   *Done when:* the campaign names one angle and one offer.
3. **Build the list.** Search your CRM first for contacts who already match, then a data provider for new
   ones. Verify every address before upload. Dedupe on email. Import new people at the first lifecycle
   stage, linked to the campaign. Preview any paid credit cost and get approval before spending it.
   *Done when:* a verified list sits in the CRM with nothing unverified on it.
4. **Personalise from signals.** For each prospect, find one real signal (a post, a hire, a funding
   round, a new office, a tool they use) and tie it to a pain the ICP actually has. Never invent a signal.
   If a prospect has none, use the angle's standard opener.
5. **Write the sequence. Keep it short.** Default to two emails: a personalised opener and a plain
   follow-up a few days later. An angle ladder of three steps (day 0, about day 3, about day 5–8) is the
   upper limit. Each email under about 100 words, one ask, no attachments. Stop sending to a lead the
   moment they reply. Show a sample of real rendered emails to the user and activate nothing until they
   approve it.
   *Done when:* the sequence is approved and saved inactive, ready to start.
6. **Send within caps.**
   - About 1,500 cold sends a month per warmed domain (roughly 50 a day) as a conservative ceiling.
   - Spread volume across many mailboxes; keep each mailbox's daily cold volume low.
   - A campaign-level cap (for example 500 a day) stops one campaign starving the others.
   - Pull a mailbox out of rotation if its bounce rate reaches **3.5%**.
   - Move each lead from New Lead to Contacted when the first email sends.
7. **Qualify, by a human.** A person marks each replying lead Qualified or Unqualified from the actual
   conversation. Do not auto-qualify from reply sentiment. Book meetings from positive replies the same
   day.
8. **Nurture the rest.** Active touch every 7 days for engaged non-buyers, passive every 30 days. Six
   months before writing anyone off.
9. **Close the run** with the three records below.

## Measure it

Close every run with three records:

1. **CRM.** Every reply becomes a contact at the right lifecycle stage, linked to this campaign.
2. **Counts.** The raw input numbers below, recorded against this playbook in your campaign tracker.
   Never record a rate; rates are derived from counts. If the campaign runs several playbooks, record
   against this one explicitly.
3. **Run note.** One line on what this run did, plus optional bullets (angle used, mailboxes pulled,
   best subject line), in a run log with author and date. Keep it out of the campaign's hand-written
   notes field.

| Key | Meaning | Type |
|---|---|---|
| `emails_sent` | Emails sent | input |
| `opens` | Opens (unreliable; treat as directional) | input |
| `clicks` | Clicks, if you track them at all | input |
| `replies` | Replies of any kind | input |
| `positive_replies` | Replies showing interest | input |
| `bounces` | Bounced emails | input |
| `unsubscribes` | Opt-outs | input |
| `leads` | New leads added to the campaign | input |
| `contacted` | Leads who received the first email | input |
| `completed` | Leads who finished the sequence without replying | input |
| `opportunity_value` | Value of opportunities opened | input |
| `open_rate` | `opens` ÷ `emails_sent` | derived |
| `click_rate` | `clicks` ÷ `emails_sent` | derived |
| `reply_rate` | `replies` ÷ `emails_sent` | derived |
| `positive_reply_rate` | `positive_replies` ÷ `replies` | derived |
| `bounce_rate` | `bounces` ÷ `emails_sent` | derived |

Many teams don't track clicks on cold email at all: tracked links can hurt deliverability, and privacy
proxies make opens noisy. Reply rate is the number that matters.

## Benchmarks

Starting assumptions. Replace with your own once two campaigns and 30 sends exist.

- About 65% of a verified list is inbox-placed; about 1% of sends get a reply as a conservative default.
  The right offer to the right list gets 20–30% opens.
- Personalised sends of 200–300 a day across a warmed fleet beat larger bulk blasts.
- Running cost around $180 a month for one warmed domain's worth of tooling.
- Capacity: about 1,500 sends a month per warmed domain.
- Worked illustration of a launch plan: weeks 2–4, outreach only (LinkedIn plus email) with no spend and
  a target of 2–3 interested prospects; weeks 5–8, add paid at $3–6k a month aiming for $70–140 per lead,
  where about 20% of leads convert; weeks 8–12, scale only if pilots convert.

## Tools worth using

Prospect data: Apollo, Clay. Sending and warm-up: Instantly, Smartlead, PlusVibe. Verification:
NeverBounce, ZeroBounce. Authentication checks: MXToolbox, Google Postmaster Tools.

## Pitfalls

- Sending from your main domain, or skipping warm-up.
- Long drips. Two emails, three at most, then stop.
- Raising per-mailbox volume instead of adding domains.
- Auto-qualifying from sentiment. A person reads the reply.
- Running a newsletter from a cold-outbound domain. Use [Newsletter](../newsletter-playbook/SKILL.md) and a
  separate domain.
- Personalisation that is invented. If the signal isn't real, don't use it.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
