---
name: content-channel-router
description: Decides, for a piece of content already judged worth sharing, which audiences it should reach (market, existing clients, internal team), which channel and format fit each, and which producer skill should write it - based on the content type, the assets actually available, and how each channel is consumed. Use when someone asks "where should this go?", "LinkedIn or blog?", "what format fits this?", or as the routing step inside content-outflow-pipeline.
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Content Channel Router

The same shipped feature can be a LinkedIn carousel for prospects, a short "go try this" for the team and nothing at all on YouTube, because nobody recorded a walkthrough. This skill makes that call per audience, from what the content actually contains, and refuses to recommend a format the assets cannot support. It is a routing decision only: it does not decide whether to post (see [content-post-worthiness-check](../content-post-worthiness-check/SKILL.md)) or what the copy says (that is the producer's job).

## When to use

- After an item has passed the worthiness check.
- Planning where a finished asset should be distributed.
- Inside [content-outflow-pipeline](../content-outflow-pipeline/SKILL.md).

## Inputs

- **The item:** topic, summary, angle, and the underlying file.
- **Available assets:** screenshots, a complete before-and-after narrative, metrics, demoable material (a workflow that could be screen-recorded), client approval status.

## Outputs

One or more recommendations, each `(audience, channel, format, producer or PENDING)` with a one-line rationale naming the deciding factor. Multi-channel is the normal case.

## Steps

1. **Build the asset card.** Read the underlying file. Note images, narrative completeness, numbers, demoable material. Classify the content type with the same categories as the worthiness check (shipped feature, case study, guide, industry insight, milestone, minor fix). Done when you know exactly what you can build from.
2. **Check audience fit independently for each of three:**
   - **Market:** would it build trust or show expertise to prospects and the industry?
   - **Existing clients:** does it help them solve a problem, understand a change or see proof of results?
   - **Internal team:** do they need to know, or act (try a feature, retest a fix)?
   Route to every audience that applies.
3. **Pick channel and format per audience** using the matrix.

   | Content signal | Channels | Format | Why |
   |---|---|---|---|
   | Shipped feature with screenshots | LinkedIn + internal team | Carousel or image with caption; short "go try this" note internally | Visual proof drives engagement; the team needs a quick call to action |
   | Shipped feature with a demoable walkthrough | Video (YouTube, Shorts) | Short demo video | Viewers expect to see it work |
   | Client win or case study (client-approved) | LinkedIn + client email + website case-study page | Carousel or long-form write-up | Builds trust with prospects and clients at once |
   | Guide, framework, how-to | Website or blog + LinkedIn teaser | Long-form article; short excerpt linking to it | Evergreen value belongs on an owned page |
   | Industry insight, thought leadership | LinkedIn | Text post | Fits short-form professional reading; rarely needs a second channel |
   | Minor fix, internal only | Internal team | Short note | No external story; the team still needs to retest |
   | Company milestone | LinkedIn + internal team | Text or image post; internal announcement | Worth marking in both places |
   | Text-only insight, no visuals | LinkedIn or client email | Text post or plain email | Format is constrained by the assets |

   **Channel consumption notes:**
   - LinkedIn: short attention, scroll-stopping hook, professional tone; text, carousel or short video, not long-form.
   - YouTube: longer attention, but only if there is something to watch.
   - Client email: the reader has context; tolerates more detail and needs less hook; good for guides, updates and ROI stories.
   - Internal chat or email: very short and action-led; a screenshot and a sentence is often enough.
   - Website or blog: evergreen, searchable, revisited; the home for anything with lasting reference value.

   Never recommend video without demoable material, or a carousel without several real visual points. If nothing in the matrix fits, reason from audience, assets and consumption rather than forcing the nearest row.
4. **Match a producer.**

   | Channel | Producer |
   |---|---|
   | LinkedIn and social | [monthly-content-calendar](../monthly-content-calendar/SKILL.md), [markdown-to-linkedin-post](../markdown-to-linkedin-post/SKILL.md), [markdown-to-social-carousel](../markdown-to-social-carousel/SKILL.md) |
   | Blog, guide, case study, whitepaper | [notes-to-blog-post](../notes-to-blog-post/SKILL.md), [notes-to-case-study](../notes-to-case-study/SKILL.md), [knowledge-to-buyer-journey-content](../knowledge-to-buyer-journey-content/SKILL.md) |
   | Video | [short-form-reel](../short-form-reel/SKILL.md), [markdown-to-motion-video](../markdown-to-motion-video/SKILL.md) |
   | Client email | [markdown-to-html-email](../markdown-to-html-email/SKILL.md) |
   | Internal team note | PENDING unless you have a producer; a chat post with a screenshot and one sentence is the right shape |

5. **Report** every recommendation with its rationale. Mark channels without a producer as `PENDING` rather than dropping them.

## Example

A shipped bulk-import feature, worth posting, with screenshots and a real before-and-after metric:
- Market, LinkedIn, carousel: visual proof plus a metric fits the feed.
- Internal team, chat note "go try this": PENDING if no internal producer exists.
- YouTube: not recommended; only screenshots were captured, so a video would have nothing to show.

## Pitfalls

- Collapsing to one channel because it is simpler to report.
- Routing text-only content into video because video "performs better". It only performs if there is something to watch.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
