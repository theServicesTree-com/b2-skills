---
name: brand-guidelines-deck
description: Builds an 8-section Brand Guidelines presentation (.pptx) for any brand, styled entirely in that brand's own colors and fonts so it reads as self-published, by mining the brand's existing files or taking details manually, with clearly marked placeholders for anything missing. Use when someone asks for brand guidelines, a brand book, a brand style guide, a brand identity deck, or wants to document a brand's look and feel.
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Brand Guidelines Deck

Most small services firms have a logo and a vague sense of their colors, and nothing else written down. That is why their decks, proposals and social posts all look slightly different. This skill turns whatever exists into a working brand book in one pass: it pulls logo, colors, tone and context from the brand's own files, confirms them with you, and produces an 8-section deck in the brand's own palette. Gaps become obvious bracketed placeholders, so the deck is usable as a draft on day one and complete once the gaps are filled.

## When to use

- A client or your own firm has no brand guide, or an outdated one.
- Onboarding a new client whose assets are scattered across folders.
- Before building a website, deck or campaign, so every later asset has one reference.

## Inputs

Either path works; partial input is fine. Only the brand name is required.

**Path A - brand folder (preferred).** A folder or shared-drive link holding the brand's logo, documents, past collateral and context.

**Path B - manual details:**
1. Brand name
2. Logo files (primary, stacked, horizontal, mono, reversed) and icons
3. Slogan or tagline
4. Brand colors as hex (primary, secondary/accent). The most important input; the whole deck is colored from these.
5. Typography: heading and body fonts with fallbacks
6. Strategy basics: story, mission, vision, values, audience
7. Voice and tone: adjectives, words to use, words to avoid
8. Governance: approver, asset-library location, brand contact

If the user says "just use placeholders", build the full deck with placeholders and a neutral palette.

## Outputs

A widescreen 16:9 `.pptx` named `<brand>-brand-guidelines.pptx` in the user's output folder, styled entirely in the brand's palette, with no third-party branding.

## Steps

1. **Ask for the brand folder first.** Phrase it so both paths are clear: "Point me to the brand's folder and I'll pull logo, colours, tone and context from it, or give me the details manually. Anything I can't find becomes an editable placeholder." Done when you have a folder or manual details.
2. **Mine the folder.** Extract:
   - Logo and assets (`.png`, `.svg`, `.jpg`, `.eps`, `.ai`); note primary and variations; prefer transparent PNG or SVG.
   - Colors from any existing style document; otherwise sample the dominant colors from the logo.
   - Name and tagline from logos, decks, proposals or the folder name.
   - Tone and voice inferred from website copy, proposals and marketing material.
   - Mission, vision, values and audience from any strategy, ICP or positioning documents.
   - Fonts used in existing branded files.
   Done when each item is either found (with its file) or listed as a gap.
3. **Confirm before building.** Summarize: brand name, colors with hex, logo file, tone words, and the gaps that will become placeholders. Wait for confirmation or corrections. Lock the hex codes.
4. **Derive the color system.**
   - Primary = dominant brand color (section titles, banners, footers).
   - Secondary/accent = supporting color (highlights, dividers, swatches).
   - Light tint of the primary (about 10 to 15% over white) for backgrounds; a near-black for body text.
   - Pick text color per background by luminance so everything stays readable.
   - One color supplied: generate a complementary accent and a neutral gray.
   - No colors: neutral placeholder palette (dark slate with a muted gold accent), swatches labelled as placeholders.
   Always honor supplied colors exactly.
5. **Build the deck** with python-pptx (or the presentation tool in your session). Cover slide (name, slogan, logo, primary color) and a contents slide, then eight sections, each with a divider slide in the primary color and one or more content slides:
   1. **Brand strategy and foundation:** story, mission and vision, 3 to 5 core values, target audience and their pains.
   2. **Logo and identity:** primary logo and lockups, variations (stacked, horizontal, mono, reversed), clear space and minimum size, misuse (no stretching, recoloring, shadows).
   3. **Color palette:** primary and secondary/accent swatches rendered from the hex codes, with formulas: CMYK for print, RGB and hex for digital, Pantone if known.
   4. **Typography:** H1/H2/H3 typefaces, body text, hierarchy (weights, line heights, letter spacing) with a live type-scale specimen.
   5. **Imagery and visual assets:** photography style (mood, light, composition), illustration and icon style (line weight, filled or outlined), do's and don'ts.
   6. **Voice and tone:** 3 to 5 voice adjectives, how tone shifts by channel, words to use and avoid.
   7. **Brand in application:** stationery, digital assets (email signature, social graphics, slide templates), marketing materials (brochures, ads, landing pages).
   8. **Governance and contact:** approval process (who is responsible, accountable, consulted, informed), file library location, brand contact.
   Fonts: heading font from the brand with Arial/Calibri fallback; body font from the brand with Georgia/Calibri fallback.
6. **Apply placeholders.** Missing text: bracketed prompt in the body color, e.g. `[Add mission statement]`. Missing logo: outlined rectangle labelled `[Logo]`. Missing colors: swatches labelled "Placeholder - replace with brand color". No slide is ever blank.
7. **Deliver.** Save the file and offer to place a copy in the brand's own marketing folder.

## Output format

The .pptx, plus a chat summary: slide count, palette used (hex), fonts used, and the list of placeholders still to fill.

## Quality checks

- Every color on every slide derives from the locked hex codes or their tints.
- Text contrast is readable on every background.
- The deck carries no branding other than the brand's own.
- Every placeholder is bracketed and easy to search for.
- Nothing about the brand (mission, values, audience) is invented; unsupported items are placeholders.

## Pitfalls

- Sampling colors from a compressed JPG logo. Prefer the SVG or a style document.
- Writing a mission statement for the client. Offer a draft only if asked, and mark it as a draft.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
