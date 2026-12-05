---
name: paid-ad-copy
description: Writes paid ad copy for Google Search, Meta, LinkedIn, YouTube and display, with at least two variants per ad, every platform character limit counted and verified, and the copy framework chosen by audience temperature. Use when someone says "write an ad", "ad copy", "Google Ads headlines", "Facebook ad", "LinkedIn sponsored content", "retargeting copy", "video ad script" or asks for any paid advertising text.
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Paid Ad Copy

Most ad copy fails for one of two reasons: it gets truncated because nobody counted the characters, or it speaks to a cold audience as if they already know the brand. This skill fixes both. It counts every element against the platform limit, picks the framework from the audience's temperature (cold, warm, retargeting), and always returns at least two variants so you have something to test. It writes copy that matches what the landing page actually delivers, because a click that lands on a different promise is money spent to lose trust.

## When to use

- Writing search, social or display ads for a campaign.
- Refreshing tired creative, or writing an A/B challenger to a running ad.
- Scripting a short video pre-roll.
- After a [campaign-brief](../campaign-brief/SKILL.md) has set the goal, audience and offer.

## Inputs

Confirm all of these before writing:

- **Brand voice:** a voice document, past ads or website copy; otherwise ask for 3 tone words.
- **Campaign goal:** awareness, traffic, leads or conversions.
- **Platform:** Google Search, Google Display, Meta (Facebook and Instagram), LinkedIn, YouTube, other.
- **Audience segment:** cold, warm or retargeting.
- **Offer or hook:** what the ad promotes.
- **Landing page URL:** so the CTA and promise match.
- **Existing creative (optional):** to match or beat.
- **Primary keyword:** required for search ads.

If the brief has gaps, show the missing fields as a short checklist and ask before writing.

## Outputs

A markdown file named `YYYY-MM-DD_<platform>_<campaign-slug>.md` in the campaign folder (video scripts in a `video-scripts/` subfolder), following the output format below.

## Platform specs

### Google Search
| Element | Limit |
|---|---|
| Headline | 30 characters, write at least 3 |
| Description | 90 characters, write at least 2 |

Include the primary keyword naturally in at least one headline.

### Meta (Facebook and Instagram)
| Element | Limit |
|---|---|
| Primary text | 125 characters visible in preview, 500 in full |
| Headline | 40 characters |
| Description | 30 characters |

Write a punchy primary text of 125 characters or fewer, plus one expanded version.

### LinkedIn Sponsored Content
| Element | Limit |
|---|---|
| Introductory text | 150 characters in preview, 600 in full |
| Headline | 70 characters |
| Description | 100 characters |

Professional tone. Lead with a stat, a question or a bold, defensible claim.

### YouTube and video
- Skippable pre-roll: the hook lands in the first 5 seconds; total 15 to 60 seconds.
- Structure: hook, problem, solution, CTA.
- Deliver with timestamps and `[VISUAL CUE]` notes.

### Display and banner
- Headline up to 25 words, body up to 50 words, CTA 2 to 5 words.

Platforms change limits; if a limit matters for a launch, check the platform's current spec.

## Copy frameworks

| Framework | Use for | Shape |
|---|---|---|
| PAS (problem, agitate, solution) | Cold audiences, awareness | Name the pain, show its cost, present the fix |
| AIDA (attention, interest, desire, action) | Mid-funnel, warm | Hook, relevant detail, outcome they want, clear next step |
| Social proof | Retargeting | A real result or quote, then the action |

State the framework at the top of the output.

## Steps

1. **Load the voice.** Read the brand's voice material. Done when you can name 3 tone words and any banned words.
2. **Confirm the brief.** Run the input checklist. Done when goal, platform, audience, offer and URL are confirmed.
3. **Pick the framework** from audience temperature. Done when stated.
4. **Write at least two variants.** Variant B takes a different angle or framework, not a reworded A. Done when both are complete for every element the platform needs.
5. **Count characters.** Count each element and write the count beside it. Anything over the limit is rewritten, not trimmed mid-word. Done when every count is at or under limit.
6. **Run the quality checks** below, then save the file.

## Output format

```
BRAND: <name>
PLATFORM: <Google / Meta / LinkedIn / YouTube / Display>
CAMPAIGN GOAL: <Awareness / Traffic / Leads / Conversions>
AUDIENCE: <Cold / Warm / Retargeting>
FRAMEWORK: <PAS / AIDA / Social proof>
---
VARIANT A:
  Headline 1: <text> (<n> chars)
  Headline 2: <text> (<n> chars)
  Headline 3: <text> (<n> chars)
  Description 1: <text> (<n> chars)
  Description 2: <text> (<n> chars)

VARIANT B:
  <alternate angle or framework, same fields>
---
NOTES: <what the A/B test isolates and which result would change the next round>
```

For Meta and LinkedIn, replace the fields with primary or introductory text, headline, description and CTA button (for example Learn More, Sign Up, Get Quote, Contact Us, Register).

## Conversion principles

- Lead with the benefit, not the feature.
- Be specific: numbers beat vague claims, but only numbers you can stand behind.
- Match temperature: cold audiences need education, warm ones need a reason to act now.
- One idea per ad.
- The CTA is a verb: "Get started", "Book a call", "Download now".
- The copy accurately represents what happens after the click.

## Quality checks

- [ ] Every character count written and within limit
- [ ] Primary keyword present (search)
- [ ] At least two genuinely different variants
- [ ] CTA is clear and action-led
- [ ] Copy matches the landing page offer
- [ ] Brand voice applied
- [ ] Any stat, testimonial or result is real and approved; otherwise marked `[needs confirmation]`

## Pitfalls

- Testing two variants that differ by one word. Test angles, not synonyms.
- Social-proof copy without real proof. Use PAS or AIDA until you have a real quote or result.
- Urgency that is not true ("only 3 spots left"). It erodes trust and can breach platform policy.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
