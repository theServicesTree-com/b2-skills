---
name: linkedin-outreach-messages
description: Writes two peer-level LinkedIn DMs or InMails for one prospect - a light service intro and a case-study-led message - each under 100-120 words with one low-pressure ask, no buzzwords and no AI tells. Also supports a strict JSON mode for tools that generate messages programmatically. Use when someone says "write a DM", "craft an InMail", "write cold outreach to this person", "message this prospect", or "write a follow-up".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# LinkedIn Outreach Messages

Cold messages get ignored for three reasons: they read like a template, they read like a vendor, or they read like a machine. This skill writes two short messages that avoid all three. The first opens with something specific from the prospect's profile and mentions your service lightly. The second leads with one real result you delivered for someone in their world. Both talk peer to peer, end with a single small ask, and stay under 100 words.

## When to use

- Writing a first message to a specific prospect.
- Following up on [linkedin-prospect-fit-analysis](../linkedin-prospect-fit-analysis/SKILL.md), whose table already covers the prospect and your profile.
- Writing the email version of the same outreach (same rules, add a subject line).

## Inputs

If coming from the fit analysis, confirm items 1 and 2 from that table and ask only for 3 and 4.

1. **Prospect snapshot** - name, role, company, industry, and one recent activity or achievement from their profile.
2. **Your profile** - name, title, company, what you do, who you serve.
3. **Your services** - the ones most relevant to this prospect.
4. **Case study** (for message type 2):

   | Field | Answer |
   |---|---|
   | Client industry | |
   | Problem they had | |
   | What you did | |
   | Result / value delivered | |

   If no case study is ready, suggest the kind that would fit this prospect, ask the user to supply a real one, and draft type 2 with `[CASE STUDY: insert here]`.

## Outputs

Two messages per prospect, plus a three-line note on the case study used.

## Steps

1. **Collect inputs.** Done when you have all four, or a clear placeholder for the case study.
2. **Apply the universal rules to both messages.**
   - **Peer level.** Write as an equal, not a vendor or a fan. Casual, normal, human.
   - **No buzzwords.** Avoid: synergy, leverage, value-add, holistic, game-changer, cutting-edge, seamless, unlock, harness, supercharge, 10x, delve, robust, navigate the landscape, foster, elevate, AI-powered (unless quoting them), next-gen, revolutionary.
   - **No AI tells or cliches.** Avoid "caught my eye", "I came across", "I hope this finds you well", "I noticed you're a decision maker", "truly inspired". Use plain verbs: "saw", "got curious", "made me stop and look".
   - **No em dashes.** Use full stops and line breaks. Short sentences read more human.
   - **Structure.** Greeting on its own line with a comma. Blank line. Body in 1 to 2 short paragraphs. Blank line before the ask if it is a separate thought.
   - **Reason before reference.** Say why you noticed something before naming it: "I work in AI myself, so when I read your tagline..." not "Your tagline caught my eye, and I work in AI."
   - **Only ask for a conversation.** No podcast, workshop or newsletter offers.
   - **Under 100 words.** Every sentence earns its place.
   - **One ask.** No stacked questions, no pressure language.
   - **Only real ground.** Never imply shared employers, mutual contacts or experiences that are not in the inputs.
3. **Write message type 1 - service intro.** Use for cold outreach where you open with relevance and a light offer.
   - Open with their industry or focus, pulled from the profile; show you looked at their work, not just their title.
   - Mention one recent activity or achievement; this proves the message is not templated.
   - Introduce what you do, framed for their industry, not as a capability list.
   - End with a simple, low-pressure ask.

   Shape:
   ```
   Hi <Name>,

   Saw you're <role context> at <Company>. I <your context>, so when I <read/saw> your <specific thing>, I got curious. How is the team actually <doing the thing> day to day?

   I <build/work on> <your offer>, so always interested to hear what's working for others.
   ```

   Calibration:
   - Too cheesy: "I came across your incredible profile and was truly inspired by everything you've accomplished..."
   - Too salesy: "We deliver cutting-edge AI solutions with proven ROI across multiple verticals..."
   - Too machine-like: "Hi Dana - noticed you're one of the decision-makers at Northwind Media. Your 'AI-Powered Marketing' tagline caught my eye - I'd love to know how the team is using AI."
   - Right:
     > Hi Dana,
     >
     > Saw you're one of the decision-makers at Northwind Media. I work in AI myself, so when I read your "AI-Powered Marketing & Digital Solutions" tagline, I got curious. How is the team actually using AI day to day?
     >
     > I build AI agents for agencies, so always interested to hear what's working for others.

   3 to 4 short sentences across 2 paragraphs.
4. **Write message type 2 - case study led.** Use when a specific, relevant result is available; specificity raises reply rates.
   - Open with something specific and recent from their profile: a current challenge, a recent move, a growth signal (scaling a team, entering a market, launching a service line).
   - Bridge straight to the case study, framed as something that happened in their world, not a pitch.
   - One sentence on the situation, one on the outcome.
   - Close with a low-pressure question.

   Calibration:
   - Too generic: "We work with agencies and have helped many clients grow. I think we could do the same for you."
   - Too pitchy: "Our AI solutions have delivered measurable ROI across multiple verticals..."
   - Right:
     > Hi <Name>,
     >
     > Saw you <specific thing from their profile>. Had a client in <their industry> facing <pain point>. We <one sentence on what was done>, and <result>.
     >
     > Curious if you're dealing with anything similar. Worth 20 minutes?

   4 to 5 short sentences across 2 to 3 paragraphs.
5. **Revise on feedback.** If the user says the messages feel long, salesy or flat, rewrite with a tighter structure and a sharper first line; the first line matters most. Keep a short list of the user's edits (for example "prefers 'Hey' to 'Hi'") and apply them to every later message in the session.
6. **Batch.** With several prospects, produce both messages for one before moving to the next.

## Output format

```
## Message 1 - Service intro: <Prospect>

<message>

---

## Message 2 - Case study: <Prospect>

<message>

---
Case study used: <one line>
Industry match: <prospect's industry>
Pain point targeted: <problem the case study addresses>
```

### JSON mode (for tools and extensions)

When called by a program with one prospect as JSON, return only valid JSON: no markdown, no commentary, no code fence.

Input:
```json
{
  "prospect": {"first_name": "", "last_name": "", "full_name": "", "headline": "", "title": "", "company": "", "industry": "", "location": "", "linkedin_url": ""},
  "sender": {"name": "", "title": "", "company": "", "offering": ""},
  "dm_type": "case_study"
}
```
`dm_type` is `"standard"` (type 1) or `"case_study"` (type 2, the default).

Output:
```json
{"subject": "Quick question on <topic>", "body": "Saw your push into ...\n\nHad a client in ...\n\nWorth 20 minutes?"}
```

Rules in JSON mode:
- Subject: 4 to 8 words, no emoji, previews the topic not the ask, no clickbait.
- Body: all rules above; at most 100 words for type 1 and 120 for type 2; real `\n\n` between paragraphs.
- No placeholders: substitute values directly. If a fact is unknown, drop that line.
- No sign-off; the sender signs in the LinkedIn UI.

## Quality checks

- Word count under the limit for each message.
- Zero em dashes, zero words from the banned list.
- Exactly one question or ask per message.
- Every reference to the prospect is something actually on their profile.
- The case study is real and supplied by the user, or clearly marked as a placeholder.

## Pitfalls

- Sending the same opener to a batch. If two prospects get the same first line, rewrite one.
- Messages are drafts. Sending is always the user's action.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
