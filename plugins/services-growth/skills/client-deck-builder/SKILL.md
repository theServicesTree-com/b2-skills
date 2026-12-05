---
name: client-deck-builder
description: Produces a client-ready .pptx deck end to end - gathers brand context for whoever the deck represents, ingests a source document or researches the topic, confirms visual direction, gets a slide-by-slide outline approved, then builds the deck with takeaway headlines and speaker notes on every slide. Use when someone asks for a slide deck, pitch deck, sales deck, investor deck, capabilities deck, proposal deck, or "turn this document into a presentation".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Client Deck Builder

A client-grade deck is not prettier slides; it is a clear argument. The single biggest lever is the headline: "Demand is collapsing in Q3" does work that "Q3 Demand Analysis" never will. This skill gathers who the deck is for and what it must achieve, gets an outline approved before building (which saves a full rebuild), and then holds every slide to one idea, a takeaway headline and speaker notes the presenter can actually say. The output should look like something a senior consultant would hand over.

## When to use

- A pitch, sales, capabilities, proposal or investor deck for an external audience.
- Turning a case study, report or brief into a presentation.

Not for internal status updates, one-page summaries or Word documents.

## Inputs

Ask in batches of 2 to 4 questions; confirm even when context exists.

**Ownership and brand**
- Whose deck is it (your firm, a client, a partner)? Do not assume.
- Who presents it (may differ from the owner, for example an agency presenting for a client)?
- Brand assets: logo, colors, fonts, a full brand guide, or a neutral professional theme. Look for the owner's brand folder (or a [brand-guidelines-deck](../brand-guidelines-deck/SKILL.md)) before asking, and confirm what you found.
- Tone: formal and corporate, confident and consultative, warm and friendly, bold and punchy.

**Source material:** a document to read, pasted content, research from scratch (then ask topic, audience, desired outcome, must-include points), or dictation.

**Audience and purpose**
- Who is in the room (for example a CMO at a mid-market firm, a procurement committee, an investor partner)?
- Goal: win a client, pitch a project, educate and build authority, close a sale, raise capital, client update.
- Length: short (5 to 8 slides), standard (10 to 15), long-form (16 to 25), open.

**Visual direction**
- Style: minimalistic modern (recommended default for consulting and B2B), text-forward, graphics-intensive, data-heavy, icon-led.
- Imagery: stock photography, abstract or geometric shapes, icons only, brand illustrations, type only.
- Anything to include or avoid.

## Outputs

One `.pptx` (for example `decks/YYYY-MM-DD_<deck-slug>.pptx`) with speaker notes on every slide; optional PDF export.

## Steps

1. **Gather inputs** as above. Done when owner, audience, goal, length, style and source are confirmed.
2. **Ingest or research.** With a document, read all of it and extract the narrative spine, data points, quotes and audience-specific language before shaping anything. Without one, research the topic from credible sources. Done when you have the facts the argument needs, with sources.
3. **Propose the outline and stop.** Title plus a one-line description per slide. A strong client deck usually contains: cover; the problem or context; the stakes (cost of inaction); the proposed approach; why us (proof); case study or evidence; what we specifically propose; timeline and next steps; closing CTA. Adapt the opening to the purpose: a sales deck leads with the prospect's problem, an investor deck with the market opportunity, a capabilities deck with positioning and proof, an educational deck with the audience's current belief and the shift you propose. Done when the user explicitly approves.
4. **Build.** Use python-pptx or your presentation tool, applying:
   - Title slide: owner's logo (or recipient's name), title, date, presenter. No clutter.
   - One idea per slide; split any slide with two.
   - Headline titles that state the takeaway.
   - One title size, one body size, one accent size, set once.
   - Brand colors as accent only, unless the brand guide says otherwise.
   - Charts labelled directly rather than via legend; no gridlines or chartjunk.
   - Speaker notes of 2 to 3 sentences on every slide: the words the presenter will say.
   - Closing slide: one clear CTA, contact details, a single next-step ask.

   | Style | Rules |
   |---|---|
   | Minimalistic modern | About 20 words per slide at most, large numbers, generous margins |
   | Text-forward | Takeaway headline plus a 3 to 4 bullet supporting block |
   | Graphics-intensive | Full-bleed image left and content right, or hero numbers centre stage |
   | Data-heavy | One chart per slide; the headline states the chart's insight |
   | Icon-led | 3-up or 4-up icon grids with short captions, one icon style throughout |

   Done when every slide meets the checks below.
5. **Deliver.** Save the file and offer a revision pass on specific slides and a PDF export for emailing.

## Quality checks

- [ ] Outline approved before building.
- [ ] Every title states the takeaway.
- [ ] One idea per slide; consistent type hierarchy.
- [ ] Brand colors used as accent.
- [ ] Every slide has 2 to 3 sentences of speaker notes.
- [ ] Charts directly labelled, no chartjunk.
- [ ] Closing slide has one CTA.
- [ ] No names, contact details, pricing or results that were not supplied or sourced.

## Neutral fallback

Deep navy `#0F2A44` primary, warm gray `#6B6B6B` secondary, one accent: gold `#C9A24B` for a consultative tone or blue `#1F8FFF` for a tech tone. Type: Inter or Calibri.

## Pitfalls

- AI-deck clichés: stock photos of people in suits shaking hands, glowing brains, handshake icons. Avoid unless asked.
- Topic titles ("Our Approach"). Rewrite as a claim ("We cut onboarding from six weeks to two").
- Building before the outline is approved.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
