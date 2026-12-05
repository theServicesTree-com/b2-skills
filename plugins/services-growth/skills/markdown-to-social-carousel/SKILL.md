---
name: markdown-to-social-carousel
description: Converts a markdown draft into an 8 to 10 slide social carousel for Instagram, LinkedIn document posts or TikTok - a narrative arc from scroll-stopping cover to CTA, one idea per slide, rendered as branded PNGs (or a single PDF for LinkedIn) with platform safe areas, a caption and per-slide alt text. Use when someone says "make a carousel from this", "Instagram carousel", "LinkedIn document post from this markdown" or "carousel slides for this draft".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Markdown to Social Carousel

A carousel is a tiny slide deck read with a thumb. If the cover does not stop the scroll, the other nine slides do not exist, so this skill gives the cover the most attention and then keeps every following slide to one idea and about twenty words. It renders real image files in the brand's fonts and colors, keeps text out of the zones the app's own interface covers, and writes alt text for every slide so the post is accessible.

## When to use

- Explainers, frameworks, hot takes, myth-busting and day-in-the-life content that breaks into steps.
- Repurposing a blog post, case study or LinkedIn post into a swipeable format.

## Inputs

- **Source markdown** (required).
- **Brand:** palette (hex), heading and body fonts as TTF or OTF files (needed for rendering), logo as transparent PNG, social handle. Past carousels that performed well, if any.
- **Platform and aspect:**

  | Platform | Aspect | Size |
  |---|---|---|
  | Instagram feed (default) | 4:5 | 1080x1350 |
  | Instagram square | 1:1 | 1080x1080 |
  | TikTok or Reels photo mode | 9:16 | 1080x1920 |
  | LinkedIn document post | 4:5 | 1200x1500, delivered as one PDF |

- **Slide count:** default 8; aim for 8 to 10 (Instagram caps carousels at a platform-set maximum, historically 10 to 20).
- **Output folder** (default: `<name>_carousel/` next to the source).

## Outputs

- `<name>_carousel/slide-01.png` ... `slide-NN.png` (PNG for crisp text; JPEG at 90% only if size-constrained).
- `<name>_carousel.zip`, or `<name>_carousel.pdf` for LinkedIn.
- `<name>_carousel.json`: caption, hashtags, alt text per slide, platform, recommended post time, brand source.

## Steps

1. **Read the source** and strip frontmatter. Done when you can state the takeaway in one sentence.
2. **Load the brand.** Confirm font files exist; if not, fall back to the closest available font and warn. Done when palette, fonts and logo are resolved.
3. **Plan the arc.**
   - Slide 1, cover: a big hook headline and a subtitle. The scroll-stopper.
   - Slides 2 to 3, setup: the problem or context, one idea each.
   - Slides 4 to N-2, body: one idea per slide, 20 words or fewer of on-slide text, a supporting visual (chart, icon, photo).
   - Slide N-1, reframe: the big takeaway in centred, quote-style type.
   - Slide N, CTA: "Save this", "Follow for more", "Comment with your take" or "DM me for the playbook", with handle and logo.
   Show the plan as a table (slide, headline, on-slide text, visual) and get approval. Done when approved.
4. **Render** with Pillow or cairo:
   - Background in a brand color; alternating light and brand-primary slides adds rhythm.
   - Headings 80 to 120pt on the cover, 60 to 80pt on body slides; body text 36 to 48pt.
   - 80px margins all round.
   - Slide number small, bottom right, in the accent color; logo bottom left on every slide except the cover; handle bottom centre.
   - **Safe area:** on Instagram the bottom 280px or so is partly covered by the app's interface. Keep important text out of it; the logo and handle can live there.
   Done when all slides render and the text fits without shrinking below the body size.
5. **Write the caption** separately from the slides: hook, short body, CTA, 3 to 5 hashtags. 150 to 300 words for Instagram, up to about 1200 characters for LinkedIn. Mirror the cover hook in the first line. The structure follows [markdown-to-linkedin-post](../markdown-to-linkedin-post/SKILL.md).
6. **Write alt text** for every slide: the visual plus the on-slide text.
7. **Bundle and report.** ZIP (or a single multi-page PDF for LinkedIn), JSON, then print: folder path, slide count, platform and aspect, caption preview, alt-text completeness and any placeholders removed.

## Quality checks

- The cover works on its own as a thumbnail.
- One idea and 20 words or fewer per body slide.
- No text inside the platform's covered zones.
- Alt text present for every slide.
- No `[needs confirmation]` placeholder rendered onto an image; pull them out and warn.
- No pricing, client names or contact details beyond the source.

## Pitfalls

- Full paragraphs on slides. Split, or move the detail to the caption.
- Rendering with a substitute font without telling anyone. The brand owner will notice.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
