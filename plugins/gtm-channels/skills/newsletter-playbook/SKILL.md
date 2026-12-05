---
name: newsletter-playbook
description: Runs an opt-in newsletter (email, LinkedIn newsletter, or both) as a separate motion from cold outbound. Builds the list only from people who asked, sends from a dedicated domain with an unsubscribe link and list-wide suppression, keeps a cadence, grows through referrals and partner swaps, and measures subscribers, opens, clicks and churn. Use when someone says "start a newsletter", "monthly email to clients", "LinkedIn newsletter", "grow our subscriber list", or "send an update to our list".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: gtm-channels
---

# Newsletter Playbook

A newsletter is opt-in broadcast, not cold outbound, and it runs on different rules: consent, an
unsubscribe link in every copy, list-level suppression that every sender honours, and a dedicated sending
domain so a newsletter's complaints never land on your outbound domain. It is judged on subscribers, open
and click rates and churn, not reply rate. It is a **renewable engine** and the one audience you fully
own.

## When to use

- You can write a useful issue on a schedule you can keep.
- You want an audience you own.
- Your buyers read email or LinkedIn newsletters.

## Inputs

- People who asked to hear from you: website sign-ups, lead-magnet downloads, event sign-ups, clients who
  said yes.
- A mailbox on a dedicated newsletter domain, used by no cold sequence.
- Source material for issues, and a campaign record.

## Outputs

- A kept cadence of issues, drafted and approved before each send.
- A growing opt-in list with suppression honoured.
- Clicks and leads attributed to the campaign, and the three-record close.

## Steps

1. **Choose the format.** Email reaches the inbox and you own the list. A LinkedIn newsletter gets native
   reach and in-app notifications but no subscriber export. Most B2B firms run both, with the LinkedIn
   article as the top-of-funnel twin of the email issue.
2. **Pick a cadence you can keep.** Fortnightly or monthly beats weekly-then-silent.
3. **Build the list from people who asked.** Website form, lead magnets, event sign-ups and existing
   clients who say yes. Mark the list as opt-in. Never add a cold prospect list.
4. **Set up sending properly.** A dedicated domain and mailbox, SPF, DKIM and DMARC, an unsubscribe link
   and a one-click List-Unsubscribe header in every copy, and a suppression list every sender in the firm
   honours. Don't send a list larger than the mailbox's safe daily limit; use a newsletter platform for
   larger lists.
5. **Plan issues alongside other content.** One idea per issue, drafted from real material. Keep the
   schedule visible next to everything else you publish.
6. **Send.** Send a test copy first, then show the final issue to the user and send only on approval.
   Publish the LinkedIn version the same day.
7. **Grow.** A "forward this to a colleague" line and a sign-up link in every issue; recommendation swaps
   with partners' newsletters that reach your ICP.
8. **Close the run** with the three records below.

## Measure it

Close every run with three records:

1. **CRM.** Subscribers who reply or click into a conversation become contacts linked to this campaign.
2. **Counts.** The raw input numbers below, recorded against this playbook in your campaign tracker.
   Never record a rate; rates are derived from counts. Subscriber, delivered and open counts are
   cumulative totals: record the current total, not the change. If the campaign runs several playbooks,
   record against this one explicitly.
3. **Run note.** One line on what this issue did, plus optional bullets (subject line, top link), in a
   run log with author and date. Keep it out of the campaign's hand-written notes field.

| Key | Meaning | Type |
|---|---|---|
| `subscribers` | Opt-in subscribers now | input |
| `issues_sent` | Issues sent | input |
| `delivered` | Copies delivered | input |
| `opens` | Opens | input |
| `clicks` | Clicks | input |
| `unsubscribes` | Unsubscribes | input |
| `leads_from_newsletter` | Leads attributed to the newsletter | input |
| `open_rate` | `opens` ÷ `delivered` | derived |
| `click_rate` | `clicks` ÷ `delivered` | derived |
| `churn` | `unsubscribes` ÷ `delivered` | derived |

## Benchmarks

Starting assumptions. Replace with your own once two campaigns and 30 deliveries exist.

- About 95% of an opted-in list is delivered.
- About 2.5 clicks per 100 delivered copies is a normal B2B newsletter.
- Running cost roughly $30 a month.

## Tools worth using

beehiiv or Substack for a creator-style newsletter with a discovery network; Kit for tag-on-click
automations; LinkedIn newsletters for native reach.

## Pitfalls

- Adding cold prospects to the list. It is spam, and it damages deliverability for everyone.
- Sending from a cold-outbound domain.
- No unsubscribe, or a suppression list only one sender honours.
- A cadence you can't keep.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
