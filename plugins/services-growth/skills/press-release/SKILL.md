---
name: press-release
description: Drafts a 350-450 word press release for a services firm - contract win, senior hire, partnership, launch, award, expansion or event - with a news-first headline, one approved quote, boilerplate and a distribution checklist matched to the announcement type. Use when someone says "write a press release for <client>", "draft a PR for <announcement>", "announce <news>", or "press release about <topic>".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Press Release

A press release is a one-shot format: once it goes to journalists you cannot edit it. So the work is in getting three things right before distribution: the headline leads with the news, the quote adds something the body does not, and every fact is approved for external use. This skill drafts the release in the standard structure, marks anything it drafted on someone's behalf, and builds a distribution checklist so the release reaches the outlets that cover this kind of news.

## When to use

- A client or your own firm has news: a contract win, a C-level hire, a partnership, a launch, an award, an expansion or an event.
- You need a draft for approval before distribution.

## Inputs

| Field | Required | Notes |
|---|---|---|
| Company | Yes | Whose news it is |
| Announcement type | Yes | Contract win, new hire, partnership, product or service launch, award, expansion, event |
| Core news | Yes | Who, what, when |
| Quote source | No | Name and title; defaults to the CEO |
| Quote text | No | If blank, a quote is drafted for approval |
| Distribution targets | No | Outlets, website, social pages, newsletter |
| Embargo date | No | If blank, "FOR IMMEDIATE RELEASE" |

Also useful: the company overview (for the boilerplate) and any previous releases (to match tone).

## Outputs

- `press-release_<company-slug>_<announcement-slug>_<YYYY-MM-DD>.md` in the user's chosen folder, with the distribution checklist appended.
- A short chat summary: headline, quote status, items awaiting approval, distribution targets.

## Steps

1. **Load context.** Read the company overview and any previous releases. Done when you have the boilerplate facts (what they do, founding year, location) and a sense of house tone.
2. **Draft the release** in this structure, 350 to 450 words excluding boilerplate and checklist:

   ```
   [FOR IMMEDIATE RELEASE | EMBARGOED UNTIL: <date and time zone>]

   Date: YYYY-MM-DD
   Media contact: <name> | <email>

   ## <HEADLINE - active voice, present tense, 10 words max>
   <Optional subheadline, 15 words max>

   **<CITY, COUNTRY - Date>** - <Lead: who did what, when, where, why it matters. 2-3 sentences. No jargon.>

   <Body 1: context, scale, significance.>

   <Body 2: the quote.>
   "<Quote>," said <Name>, <Title> of <Company>. "<Optional second sentence.>"

   <Body 3: supporting detail - background, numbers cleared for release, timeline, what's next.>

   ### About <Company>
   <Boilerplate>

   **Website:** <url>
   **Email:** <address>

   - END -
   ```
   Done when every bracket is filled or marked `[needs confirmation]`.
3. **Apply the headline rules.**
   - Active voice, present tense: "Acme Wins..." not "Acme Has Won...".
   - Lead with the news, not the company: "Two-Year Managed Services Contract Awarded to Acme" beats "Acme Announces...".
   - No superlatives: no "leading", "premier", "world-class".
   - 10 words or fewer; optional subheadline 15 words or fewer.
4. **Apply the quote rules.**
   - One quote, two sentences at most.
   - It must add perspective or colour, not restate the headline.
   - Attribute to the most senior relevant person.
   - If you drafted it, mark it `[DRAFT - confirm with <Name> before distribution]`.
5. **Write the boilerplate.** Format: "<Company> is a <industry> company founded in <year> and based in <city>. <One sentence on what they do and who they serve.>" Add a parent-company or portfolio affiliation sentence only if the company has confirmed it may be disclosed externally.
6. **Append the distribution checklist.** Tick only channels relevant to the announcement type (see table below).

   ```
   ## Distribution checklist
   ### Owned
   - [ ] Company website - news page
   - [ ] Company LinkedIn page
   - [ ] Parent or partner company channels (if affiliation is public)
   ### Media
   - [ ] National business press
   - [ ] Technology / trade press for the sector
   - [ ] Regional or city business press
   - [ ] Marketing and advertising trade press (awards, campaigns)
   ### Direct
   - [ ] Client newsletter / email list
   - [ ] Partner and referral network
   **Distribution owner:** <name>
   **Send-by date:** <date>
   ```
   Build the actual outlet list for the company's market and keep it in the checklist by name.
7. **Save and request approval.** Save the file. Draft (do not send) a note to the approver: subject "Press release draft ready: <company> - <headline>", body with a one-line summary, file location, distribution list and every item marked DRAFT or `[needs confirmation]`. Nothing is distributed until the approver and the quoted person have signed off.

## Announcement type to channel guide

| Type | Priority channels |
|---|---|
| Contract win | LinkedIn, company website, technology/trade press |
| C-level hire | LinkedIn, national business press, trade press |
| Partnership | LinkedIn, both partners' websites, trade press |
| Product or service launch | Trade press, LinkedIn, email list |
| Award | LinkedIn, company website, marketing trade press |
| Acquisition or joining a group | Group and company websites, LinkedIn, business press |

## Output format

The release file as above, then a chat summary: headline, word count, quote status (supplied or DRAFT), list of `[needs confirmation]` items, ticked channels, embargo.

## Quality checks

- Headline is 10 words or fewer, active, present tense, news first, no superlatives.
- Body is 350 to 450 words.
- Exactly one quote, and it is either supplied or marked DRAFT.
- No contract values, salaries or financial figures unless the company explicitly cleared them for external use.
- Embargo date and time zone are stated if there is one.

## Pitfalls

- Treating the release as editable after distribution. Agree content first.
- Distributing before an embargo lifts.
- Burying the news under company history in the lead paragraph.
- After distribution, repurpose the announcement as a LinkedIn post with [markdown-to-linkedin-post](../markdown-to-linkedin-post/SKILL.md).

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
