---
name: performance-playbook
description: Runs paid acquisition for a services firm on LinkedIn, Google and Meta, choosing between building it yourself, buying it done-for-you, partnering, or retargeting only warm audiences. Covers creatives, audiences, landing pages, lead capture into the CRM, and kill-or-scale decisions on cost per lead and ROAS. Use when someone says "run ads", "LinkedIn ads for B2B", "Google Ads for our service", "what CPL should we expect", "retargeting", or "is Meta worth it for us".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: gtm-channels
---

# Performance Playbook

Paid advertising is a **renewable engine**: it sustains a rate for as long as it is funded, and the
budget is the unit you buy more of. Every channel splits into lanes: **build** it yourself, **buy** it
done-for-you, **partner** (hand it off), or **retarget** only people who already engaged. For B2B
services, LinkedIn is usually the pick, Google Search catches existing intent, and Meta is a weak fit for
most B2B buyers. Spend follows a proven offer, never the other way round.

## When to use

- Buyers already search or scroll for what you sell.
- The offer is proven elsewhere and has a landing page.
- You can set a monthly budget and measure leads against it.

## Inputs

- The campaign's ICP, offer and budget.
- A landing page with a form that creates CRM leads tagged to the campaign.
- Ad accounts (or an agency) and tracking tags installed on the site.
- A chosen lane.

## Outputs

- Ad creatives and audiences per platform, drafted for approval.
- Live campaigns that the user approved, with leads flowing into the CRM.
- Spend, leads and return recorded; kill-or-scale decisions made on cost per lead.
- The three-record close for every run.

## Steps

1. **Choose the lane.**
   - *Build:* you set up ad accounts, write creatives, set budget and targeting.
   - *Buy:* a done-for-you setup following a specialist's documented guide.
   - *Partner:* brief an agency or contractor with budget, ICP and offer.
   - *Retarget:* a small budget shown only to people who already engaged.
2. **Draft creatives.** From the campaign brief, draft about five LinkedIn variants, one Google
   responsive search ad, and about five Meta variants if Meta is in scope, plus image prompts. Every claim
   must be true and provable. Show drafts for approval.
3. **Build audiences.** LinkedIn matched audiences (contacts and companies), Google Customer Match and
   Meta custom audiences from campaign contacts or a CRM list. LinkedIn needs at least 300 matched members;
   pool small campaigns into one audience.
4. **Build the landing page.** One page per offer, with a form that creates a CRM lead on this campaign.
   Dedupe on email and tag the source per platform.
5. **Wire lead capture.** Native lead forms (LinkedIn Lead Gen, Meta lead ads) must sync into the CRM on
   a schedule; dedupe on email and record the platform as source.
6. **Launch, with approval.** Build campaigns paused. Confirm budget, targeting and creatives with the
   user before anything starts spending.
7. **Retarget the warm (optional, and usually the best-paying B2B play).** Install the LinkedIn, Google
   and Meta tags (a tag manager is easier than editing the site). Upload warm lists: tracked-link clickers,
   newsletter openers, sequence repliers. Run one sponsored post to that audience on a small daily budget.
   Skip display retargeting networks; B2B audiences are too small for it to pay. Record warm and cold
   spend and leads separately; if warm cost per lead isn't clearly lower after a month, stop.
8. **Kill or scale.** Judge on cost per lead against the range you can afford, and on how many leads
   convert. A practical reference: $70–140 per lead, with about 20% of form-fill leads converting, so ten
   forms is roughly two conversions.
9. **Optional: identify anonymous visitors.** Vendors can name companies (and, in the US only, people)
   visiting the site. This is privacy-sensitive: only with a cookie banner and a privacy-policy line that
   says so. Treat what they find as a lead signal to research, never as consent to email.
10. **Close the run** with the three records below.

### Offline placements

Billboards, print, radio and local sponsorships fit only when buyers cluster somewhere physical (one
business district, one trade magazine, one trade show). Give every placement its own tracked short link
or QR code, buy one small placement first, and record its spend and leads here.

## Measure it

Close every run with three records:

1. **CRM.** Every lead becomes a contact linked to this campaign, with the platform as source.
2. **Counts.** The raw input numbers below, recorded against this playbook in your campaign tracker.
   Never record a rate; cost per lead and ROAS are derived. If the campaign runs several playbooks, record
   against this one explicitly.
3. **Run note.** One line on what this run did, plus optional bullets (creative that won, audience
   paused), in a run log with author and date. Keep it out of the campaign's hand-written notes field.

| Key | Meaning | Type |
|---|---|---|
| `leads` | Leads captured | input |
| `spend` | Ad spend | input |
| `return_value` | Revenue or pipeline value attributed | input |
| `warm_spend` | Spend on retargeting audiences | input |
| `warm_leads` | Leads from retargeting audiences | input |
| `cold_spend` | Spend on cold audiences | input |
| `cold_leads` | Leads from cold audiences | input |
| `cpl` | `spend` ÷ `leads` | derived |
| `roas` | `return_value` ÷ `spend` | derived |
| `warm_cpl` | `warm_spend` ÷ `warm_leads` | derived |
| `cold_cpl` | `cold_spend` ÷ `cold_leads` | derived |

## Benchmarks

Starting assumptions. Replace with your own as spend accumulates.

| Channel | Response | Typical monthly budget | Note |
|---|---|---|---|
| All paid, rolled up | ~0.4% | ~$3,000 | A month's budget reaches ~20% of the audience |
| LinkedIn (sponsored and InMail) | ~0.5% | ~$2,000 | Usually the B2B pick |
| Google Search | ~0.3% | ~$700 | Intent keywords |
| Meta | ~0.2% | ~$300 | Weak fit for most B2B |

- Capacity: about 4,000 people reached per $1,000 a month of budget.
- Cost per lead seen in practice: $70–140, with about 20% of leads converting.
- Programmatic out-of-home screens start around $20 a day.

## Tools worth using

LinkedIn Campaign Manager, Google Ads, Meta Ads Manager, Google Tag Manager. Visitor identification:
RB2B, Warmly, Dealfront (Leadfeeder), Vector. Out-of-home: AdQuick, Blip.

## Pitfalls

- Buying ads before the offer is proven. Paid amplifies a message; it doesn't fix one.
- Defaulting to Meta for a B2B buyer.
- No lead capture into the CRM, so nobody can tell which ads produced clients.
- Display retargeting on tiny B2B audiences.
- Launching without the user confirming budget and creatives.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
