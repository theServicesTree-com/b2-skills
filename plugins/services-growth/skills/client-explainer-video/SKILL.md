---
name: client-explainer-video
description: Researches a client or brand from its website, existing content and market research, distills one core message and 3 to 6 beats, writes a scene-by-scene script for the chosen video type (explainer, tutorial, product demo, social reel), gets the script and scene breakdown approved, then renders a brand-styled MP4 with Remotion. Use when someone says "make an explainer video for <client>", "create a video from their website", "turn this brand into a promo reel" or "video about what <company> does".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Client Explainer Video

Most explainer videos fail before animation starts: the script is a list of features nobody asked about, and half the claims cannot be backed up. This skill starts from the client, not the script. It reads what the client actually says about itself, checks what its buyers actually complain about, picks one message the viewer should remember, and builds the video around that. Every claim on screen traces to a source. Two approval gates (script, then scene breakdown) sit before the slow and expensive render.

## When to use

- The starting point is a company, brand or URL, not a finished script.
- Building an explainer, tutorial, demo or social reel for a client pitch or campaign.

If you already have the script, use [markdown-to-motion-video](../markdown-to-motion-video/SKILL.md) directly.

## Inputs

**Minimum:** client or brand name, website URL.

**Optional (ask only if research cannot supply it):**

| Question | Options |
|---|---|
| Video type | Explainer, tutorial or how-to, product demo, social or brand reel, custom |
| Goal and CTA | Demo or signups, sales enquiries, awareness, educate existing users |
| Audience | Confirm or correct the one inferred from research |
| Specific proof | A real stat, result or offer to feature, or none |
| Aspect ratio | 16:9 (1920x1080), 9:16 (1080x1920), 1:1 (1080x1080) |
| Pace or duration | Snappy (about 3s per scene), standard (about 5s), relaxed (about 8s), target length |
| Brand styling | Logo, colors and fonts from a brand folder, a brand guide, or neutral professional |
| Audio | None, music file, narration file, captions only |
| Output path | Default `out/<slug>.mp4` plus a `videos/` folder |

## Outputs

1. A short research brief: positioning, audience, value propositions, differentiators, tone, pains and objections, with a source for each fact.
2. An approved, scene-structured Markdown script.
3. The rendered MP4 and the reusable Remotion project, kept together with the brief.

## Video type structures

| Type | Best for | Default structure |
|---|---|---|
| Explainer | What we do and why it matters | Hook, problem, solution, 3 value beats, proof, CTA |
| Tutorial or how-to | Teaching a product, feature or process | Hook, what you will learn, steps 1 to n, recap, CTA |
| Product demo | Showcasing a specific product | Hook, problem, feature beats, benefit, CTA |
| Social or brand reel | Punchy promo, usually 9:16 | Hook, 3 punchy value beats, CTA |

These are defaults; craft a structure for a custom type.

## Steps

1. **Capture seed inputs.** Name and URL. If the video type is not given, ask now: it shapes the whole script. Done when the type is known.
2. **Research the client**, in this order:
   1. Website: home, about, products or services, public pricing. Capture what they do, who for, value propositions, differentiators, tone, named offers and any stats the site itself states.
   2. Their CMS or blog, if accessible: deeper positioning, feature detail, proof points.
   3. Market research: the category, audience pains, competitor positioning and gaps. `market-pain-discovery` in the founder-studio collection is the deeper companion.
   4. Material the user supplies: onboarding answers, briefs, brand notes (what they do, target customer, differentiators, competitors, top challenge, goals, audience pains, objections).
   Record the source of every fact. Done when the brief can be written with sources.
3. **Write the brief and extract the spine:** one core message (the single thing a viewer remembers), 3 to 6 beats ordered for the video type, and a CTA. Show it to the user to correct direction. Done when the user agrees the core message.
4. **Fill genuine gaps** in batches of 2 to 4 questions using the inputs table. Check for a brand folder before asking for brand assets. Never invent stats, testimonials, pricing, contact details or client claims to fill a gap: ask, or drop the beat. Done when every remaining field is answered or deliberately skipped.
5. **Write the script and stop.** Per scene: a short headline, an on-screen line of 12 words or fewer, and a voiceover or note carrying the detail. Include a cover scene and a closing CTA scene. Done when the user explicitly approves the script.
6. **Propose the scene breakdown and stop.** A table of scene, on-screen text, duration and animation; total runtime is the sum and must match any target. Done when the user explicitly approves.
7. **Build and render** following [markdown-to-motion-video](../markdown-to-motion-video/SKILL.md), steps 4 to 8: manual Remotion scaffold, Kinetic Editorial house style, Studio preview, render, system-Chrome fallback if the headless browser download fails. Done when the MP4 plays end to end.
8. **Deliver.** Save the MP4 with the brief and project folder. Offer a revision pass, an alternate aspect-ratio cut, and a second video type from the same brief (for example an explainer plus a 9:16 reel).

## Quality checks

- [ ] Video type confirmed with the user.
- [ ] A research brief exists; every on-screen claim traces to the website, CMS, market research or user input.
- [ ] Script approved before scaffolding; breakdown approved before rendering.
- [ ] On-screen text is 12 words or fewer per scene.
- [ ] Dimensions match the ratio; text inside safe margins.
- [ ] Brand colors used as accent unless the brand guide says otherwise.
- [ ] Runtime matches the target; audio in sync.
- [ ] No client names, contact details, testimonials or pricing that were not sourced or supplied.

## Pitfalls

- Starting with features. Start with the viewer's problem in their words.
- Stats lifted from a competitor's site or a vague "industry report". If you cannot cite it, cut it.
- Skipping the approval gates to save time. A re-render after a script change costs far more than the question.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
