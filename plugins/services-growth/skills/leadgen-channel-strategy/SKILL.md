---
name: leadgen-channel-strategy
description: Produces a research-backed B2B lead-generation channel strategy as a Word document - ICP profile, five-criterion channel scoring, per-channel analysis with sourced benchmarks, a phased roadmap and a channel comparison with a situational decision guide. Use when someone asks "which channels should I use", "lead gen strategy", "how do I get leads", "channel selection", "pipeline strategy", "GTM channels" or "where should I focus for lead gen".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Lead-Generation Channel Strategy

Services firms usually pick channels by habit: the founder likes LinkedIn, so everything goes to LinkedIn. This skill makes the choice explicit. It scores each candidate channel on five criteria for this specific buyer and market, backs every number with a live source, and splits the plan into a fast-pipeline Phase 1 and a compounding Phase 2. The output is a document a CMO can execute from, not a list of options.

## When to use

- Choosing where to spend lead-gen time and budget for a service, or re-checking the mix after a quarter of weak pipeline.
- Building a go-to-market plan for a new service line or market.
- Preparing a channel recommendation for a client.

## Inputs

Ask progressively, not all at once. Use what is already in the conversation.

**Round 1**
1. Service or offer: what it does and the outcome it delivers.
2. ICP buyer titles.
3. ICP company profile: industry, size (employees or revenue), other defining traits.
4. Geographic market.

**Round 2** (after round 1 is confirmed)
5. Current lead-gen activity and results, or "starting from zero".
6. Timeframe: pipeline needed within 30 days, 90 days, or building over 6 to 12 months.
7. Monthly budget tier (optional): under USD 1K, 1K to 5K, 5K to 15K, 15K+, flexible.
8. Brand name the document is for.

**Optional**
9. Differentiators and proof points.
10. Channels to exclude (no paid budget, no phone, no events).

Do not start research until rounds 1 and 2 are confirmed.

## Outputs

- `YYYY-MM-DD_leadgen-channel-strategy_<market-slug>.docx` in the user's chosen folder.
- A delivery summary in chat (see Output format).

## Steps

1. **Research.** Use web search for current data. Targets:
   - Market size and growth for the service category (TAM, CAGR, adoption).
   - ICP buying behavior: how they research, where they spend time, what they consume.
   - Benchmarks per channel: LinkedIn (conversion rates, CPL, B2B usage), outbound email (open and reply rates by vertical, sequence benchmarks), webinars (attendee-to-lead, MQL-to-SQL), content and SEO (close rates, ROI), podcast guesting, partnerships (referral close rates), community-led growth (peer influence on research).
   - Any extra channel the ICP or service suggests.
   Use recognized publishers: analyst firms (Gartner, Forrester, McKinsey), platform publishers (LinkedIn, HubSpot, G2), and established marketing research and benchmark reports. Every statistic needs a named source and a live URL. No invented or paraphrased-beyond-recognition numbers. Done when each candidate channel has at least five sourced data points.
2. **Score channels.** For each relevant channel, score 1 to 10 on:

   | Criterion | What it measures |
   |---|---|
   | ICP reach | How accessible this ICP is on this channel |
   | Lead quality | How well-qualified the leads are |
   | Time to first lead | How fast it produces results (10 = fastest) |
   | Cost efficiency | Cost relative to lead volume |
   | Scalability | How easily output can grow |

   Compute a weighted composite (state your weights; equal weights are fine unless the timeframe says otherwise; a 30-day need should weight time-to-first-lead higher). 7.5 and above: Phase 1 candidate. 6.0 to 7.4: Phase 2 candidate. Below 6.0: deprioritized. Standard channels: LinkedIn (organic and paid), outbound email, webinars, partnerships and co-marketing, content and SEO, podcast guesting, community-led growth. Add or drop channels for this ICP. Done when the scoring table is complete and excluded channels are noted.
3. **Phase the roadmap.** Phase 1 holds the fastest-to-pipeline channels; Phase 2 holds compounding and infrastructure channels. If the timeframe is 30 days or less, Phase 1 is outbound-dominant. If it is 6 to 12 months, Phase 1 may include content and SEO.
4. **Build the document** (use a docx-capable tool or library). Page: US Letter or A4, 1 inch margins, one sans-serif font throughout. Header with document title and brand; footer with confidentiality line and page number. Suggested palette, override with the brand's: navy `#1E3A5F` for headings and banners, blue `#2E75B6` for sub-headings, light blue `#D5E8F0` for alternating rows and stat boxes, green `#27AE60` for HIGH and strengths, amber `#E67E22` for MEDIUM and weaknesses. Sections:
   - **Cover:** title banner, a three-column row (service, market, channels evaluated), date, confidentiality notice, prepared-by line.
   - **1. Executive summary:** 2 to 3 paragraphs: what is sold to whom, why the timing matters, which channels and why, the phasing logic.
   - **2. Market context:** 4 to 5 stat callouts (market size or growth, ICP adoption signal, spend trend, urgency indicator), each with a source, then 1 to 2 sentences on what it means for lead gen.
   - **3. ICP profile:** two-column table: buyer titles, company type, geography, core pains, research behavior, buying committee size, generational profile, content preferences, preferred outreach channel (sourced where research-based).
   - **4. Channel scoring framework:** the scoring matrix, then a note on the scoring logic, the Phase 1 threshold and any excluded channels.
   - **5. Channel-by-channel analysis** (in score order): a banner with channel name, priority badge and composite score; one paragraph on fit for this ICP; a key-data table of 5 to 7 sourced benchmarks with the source named inline; 4 to 6 executable tactics; references.
   - **6. Implementation roadmap:** Phase 1 and Phase 2 tables: channel, activity, target metric, start timeline.
   - **7. References:** grouped by category, each as "Source - Title [URL]".
   - **8. Channel comparison:** 8.1 attribute table (ICP fit, lead quality, time to lead, estimated CPL range, effort, scalability, phase) with a note on CPL methodology; 8.2 strengths and weaknesses per channel, four bullets each side, grounded in section 5 data; 8.3 decision guide, at least 10 "situation or goal -> best channel" rows written for this service and these buyer titles.
5. **Validate and save.** Check the file opens and is a valid .docx package. Save to the user's chosen folder.

## Output format

```
DOCUMENT DELIVERED
Brand: <name>
Service: <service>
Market: <geography>
Channels evaluated: <n>
Phase 1: <channels>
Phase 2: <channels>
File: <path>

Next steps this enables:
- Write the Phase 1 campaign brief: campaign-brief
- Write ads for any paid channel: paid-ad-copy
- Write outbound messages: linkedin-outreach-messages
```
Link the next-step skills: [campaign-brief](../campaign-brief/SKILL.md), [paid-ad-copy](../paid-ad-copy/SKILL.md), [linkedin-outreach-messages](../linkedin-outreach-messages/SKILL.md).

## Quality checks

- All eight sections present, in order.
- Every stat callout and key-data row names its source; every reference URL is real and clickable.
- Each channel has at least five sourced data points and four strengths and four weaknesses.
- Phasing matches the stated timeframe; scoring reflects this ICP and geography, not generic B2B.
- The decision guide has at least 10 scenarios.
- Writing: direct, CMO-level, short paragraphs (2 to 4 lines), no filler openers, no em dashes, every tactic executable without further clarification.

## Pitfalls

- Benchmarks from a different market or deal size presented as if they apply. Say where a benchmark comes from.
- Scoring a channel high on reach when the ICP is reachable there but does not buy there.
- Recommending more Phase 1 channels than the team can run well. Two done properly beat five done badly.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
