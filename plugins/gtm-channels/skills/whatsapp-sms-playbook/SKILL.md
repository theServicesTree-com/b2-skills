---
name: whatsapp-sms-playbook
description: Runs WhatsApp and SMS outreach to contacts who already know you or have opted in. Checks phone coverage, drafts short personal messages and templates, sends one-to-one or as small paced broadcasts with a STOP opt-out, tracks replies and books meetings. Use when someone says "WhatsApp campaign", "message our contacts on WhatsApp", "SMS outreach", "broadcast to our list", or "follow up by text".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: gtm-channels
---

# WhatsApp/SMS Playbook

Direct messaging is where people actually reply, fast. It is also the most personal channel, so it
belongs to people who already know you or have said yes to hearing from you. It is a **finite list**:
the addressable market is your contacts with a number on a messaging app; work it and it is spent. In
many markets (South Asia, the Gulf, Latin America, much of Africa) WhatsApp is the default business
channel, and a message there outperforms an email by a wide margin.

## When to use

- Your buyers answer on WhatsApp or text.
- You already know the person, or they have opted in.
- You want a fast, short exchange: a check-in, an invitation, a follow-up after a meeting.

## Inputs

- CRM contacts with phone numbers, and a record of consent or relationship.
- A sending setup: a WhatsApp account for one-to-one and small sends, the official WhatsApp Business
  Platform for bulk, an SMS provider for text.
- A campaign record.

## Outputs

- Personal messages or templates, approved before sending.
- Sends logged per contact; replies tracked; meetings booked.
- An opt-out list that every future send honours.
- The three-record close for every run.

## Steps

1. **Find addressable contacts.** Filter the CRM to the campaign's contacts with a phone number. Not
   everyone has one. Exclude anyone who has opted out.
   *Done when:* a list of reachable contacts with a reason you may message each.
2. **Write the message.** Short, personal, one ask. Use `{first_name}` and `{company}` fields. Every
   broadcast message carries an opt-out line such as "Reply STOP to opt out." Show drafts to the user and
   send only what they approve.
3. **Send one-to-one, or as a small paced broadcast.** One message per person, never a visible group
   blast. Pace broadcasts (for example 20 seconds apart). On an ordinary WhatsApp account keep broadcasts
   small and warm (up to about 200 people): messaging strangers in bulk gets numbers banned. For bulk,
   move to the official WhatsApp Business Platform through a provider, which requires pre-approved
   templates.
4. **Honour opt-outs everywhere.** Capture every STOP reply and skip that number in every future send,
   from every sender.
5. **Use groups carefully.** A group you are already a member of is another chat; contribute there, but
   never add people to a group without their agreement.
6. **Nurture and track replies.** The chat history is the reply log. Follow up once on unanswered
   messages, log meetings booked from replies, and move engaged contacts into nurture.
7. **Close the run** with the three records below.

## Measure it

Close every run with three records:

1. **CRM.** Everyone who replies becomes or updates a contact linked to this campaign.
2. **Counts.** The raw input numbers below, recorded against this playbook in your campaign tracker.
   Never record a rate; rates are derived from counts. If the campaign runs several playbooks, record
   against this one explicitly.
3. **Run note.** One line on what this run did, plus optional bullets, in a run log with author and date.
   Keep it out of the campaign's hand-written notes field.

| Key | Meaning | Type |
|---|---|---|
| `messages_sent` | Messages sent, one per person | input |
| `responses` | Replies received (excluding STOP) | input |
| `opt_outs` | STOP replies | input |
| `meetings_booked` | Meetings booked from replies | input |
| `response_rate` | `responses` ÷ `messages_sent` | derived |

## Benchmarks

Starting assumptions. Replace with your own once two campaigns and 30 messages exist.

- About 18% of messages get a response. Running cost about $40 a month.
- SMS through a provider costs roughly $0.01–0.08 a message, depending on country.
- Worked illustration: a firm messages 60 CRM contacts who have numbers with a short personal note, gets
  about 11 responses and books 3 calls.

## Tools worth using

WhatsApp Business app for one-to-one. Official WhatsApp Business Platform providers: Wati, Interakt,
AiSensy. SMS: Twilio.

## Pitfalls

- Messaging people who never gave you their number for this purpose.
- Bulk sends from an ordinary account. The number gets banned and the relationships go with it.
- Sending without an opt-out, or ignoring a STOP.
- Long messages. If it needs scrolling, it belongs in an email.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
