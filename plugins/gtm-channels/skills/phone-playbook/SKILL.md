---
name: phone-playbook
description: Runs an outbound calling campaign for a services firm. Builds and tiers a call list, drafts a permission-based opener and discovery script, books meetings live on the call, logs every outcome and tracks connect and meeting rates. Use when someone says "cold calling", "build a call list", "write a call script", "SDR campaign", "phone outreach", or "how many dials do we need".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: gtm-channels
---

# Phone Playbook

Calling is a **renewable engine** bounded by caller capacity, not by the list. It earns its cost when the
deal size justifies a live conversation, or when you have warm leads who would rather talk than read.
Only contacts with a dialable number are addressable, and phone coverage from data providers is much
thinner than email coverage, so expect a shorter list than your email campaign. The call is won in the
first 30 seconds and in the last: lead with their problem, and close into a calendar slot while they are
still on the line.

## When to use

- The deal size justifies a live conversation.
- Buyers prefer to talk rather than read.
- You have warm leads (repliers, event contacts, inbound) to call, or a tight ICP list with numbers.

## Inputs

- CRM contacts in the ICP with phone numbers.
- The campaign brief (ICP, problem, offer).
- A caller with blocked time, and a phone setup that logs calls.
- Local calling rules for the market (for example do-not-call registers and consent rules for
  recording).

## Outputs

- A tiered call list.
- A script with opener, discovery questions and objection handling, approved before use.
- Every call logged against the contact with an outcome and a next-call date.
- Meetings booked, and the three-record close for every run.

## Steps

1. **Build the call list.** Filter CRM contacts to the ICP and check phone coverage. Remove numbers on
   do-not-call registers where they apply. Target the person who owns the problem, not a gatekeeper
   function.
2. **Tier before you dial.**
   - **A** — an active intent signal (replied, visited pricing, is hiring for the work): dial first.
   - **B** — has the problem, no signal yet.
   - **C** — general fit: batch-dial.
3. **Draft the script from the campaign brief**, and get it approved.
   - *Permission opener:* ask for under half a minute to explain why you called them specifically, then
     let them decide whether to keep talking.
   - *Problem, not product:* state the specific pain in their words. Problem-based language beats
     buzzwords by a wide margin (practitioners report around three times).
   - *Discovery:* three questions about how the problem shows up today, what it costs, and what they have
     tried.
   - *Close into the calendar:* offer two specific times, send the invite while still on the call, and
     confirm it arrived.
   - *"Just send me an email":* ask what specifically they would want to see in it, give a 20-second
     version of the answer right then, and offer to hold a tentative slot they can decline.
4. **Call in blocks.** After each block, log connects, meetings set and (later) meetings held. Mark each
   number green (reached the person), yellow (switchboard or voicemail) or red (wrong or dead). Never dial
   a red number twice.
5. **Log every call** against the contact: outcome, notes, next-call date. Record calls only where
   consent rules allow, and say so on the call.
6. **Follow up** the same day with the invite or the promised email.
7. **Close the run** with the three records below.

## Measure it

Close every run with three records:

1. **CRM.** Every call is an activity on the contact; every meeting is linked to this campaign.
2. **Counts.** The raw input numbers below, recorded against this playbook in your campaign tracker.
   Never record a rate; rates are derived from counts. If the campaign runs several playbooks, record
   against this one explicitly.
3. **Run note.** One line on what this run did, plus optional bullets (best opener, common objection), in
   a run log with author and date. Keep it out of the campaign's hand-written notes field.

| Key | Meaning | Type |
|---|---|---|
| `calls_made` | Dials | input |
| `calls_connected` | Conversations with the right person | input |
| `meetings_booked` | Meetings set | input |
| `meetings_held` | Meetings that actually happened | input |
| `connect_rate` | `calls_connected` ÷ `calls_made` | derived |
| `set_rate` | `meetings_booked` ÷ `calls_connected` | derived |
| `show_rate` | `meetings_held` ÷ `meetings_booked` | derived |

## Benchmarks

Starting assumptions. Replace with your own once two campaigns and 30 dials exist.

- Connect rate about 7%. About half the list is realistically reached by one caller in a month.
- One full-time caller costs roughly $3,200 a month and makes about 1,600 dials a month at a sustainable
  pace. Scale by adding callers.
- Data-provider phone coverage is roughly a third of email coverage.
- Worked illustration: a caller works a 400-contact ICP segment for a month, connects about 28 calls and
  books 5 discovery meetings.

## Tools worth using

A cloud phone such as Aircall or JustCall (roughly $30–70 per user per month) is worth it past about 50
dials a day, with calls logging to the CRM automatically. Power dialers such as Nooks or Orum are
overkill for a founder making 20 calls a day.

## Pitfalls

- Pitching the product in the opener.
- Ending a good call with "I'll send you something" instead of a booked slot.
- Re-dialling dead numbers.
- Calling numbers on a do-not-call register, or recording without consent.
- Improvising qualification. Write down what makes a lead qualified before the first block.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
