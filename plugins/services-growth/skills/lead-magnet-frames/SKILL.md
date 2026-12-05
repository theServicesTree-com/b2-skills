---
name: lead-magnet-frames
description: Builds a branded multi-page lead magnet, guide or brochure as editable page frames (one SVG per page that imports into Figma as real text layers) plus an optional print PDF, from a brand kit and the copy. Use when someone says "make a branded lead magnet", "turn this guide into branded pages", "rebrand this lead magnet", "make Figma frames from this", or "build an A4 brochure from this copy".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Lead Magnet Frames

A lead magnet only earns an email address if it looks like something worth keeping. Designing ten branded pages by hand is slow, and AI-generated images of text are not editable. This skill generates each page as a clean SVG: text stays real text, shapes and the logo stay vectors, so a designer can open the frames in Figma and polish them in minutes. The whole build is driven by one input file, so the same pages can be re-branded for another client by changing only the brand block.

## When to use

- Turning a checklist, question set or short guide into a branded downloadable.
- Re-branding an existing lead magnet for a client.
- Producing editable frames for a designer instead of a flat PDF.

## Inputs

All supplied at runtime; nothing is hard-coded.

- **Brand:** palette (hex), font stack, logo (SVG or transparent PNG). Read the brand's style guide if one exists; never invent brand values.
- **Content:** eyebrow, title (with a highlighted tail), subtitle, audience badge, section label, intro paragraphs, a list of items (each: number, label, headline with highlighted clause, one-line hook, body paragraphs, optional big stat and caption), and **one** closing CTA (heading, body, button label, tagline).
- **Output preferences:** frame size (default A4 at 595x842 points), output folder, whether to build a combined PDF.

## Outputs

- One SVG per page: `01-cover.svg`, `02-intro.svg`, `03-item-01.svg` ... `NN-item-N.svg`, `NN-closing-cta.svg`.
- Optional combined print PDF.
- `inputs.json` kept with the deliverable so the client can edit copy and re-run.
- A short README on importing into Figma.

## Steps

1. **Gather inputs.** Ask for frame size, output format (SVG frames, PDF, or both) and where the brand kit and copy live. Done when every brand value comes from the client's materials.
2. **Apply house copy rules.** Remove all em dashes and en dashes (use commas or colons; hyphens only for numeric ranges like 30-40%). Put no CTA on individual pages; consolidate into a single closing CTA frame. Done when a search of the copy finds no dashes and no per-page CTAs.
3. **Prepare the logo.** Figma renders a transparent PNG crisply. If the logo is SVG, rasterize it at 2x with headless Chromium, for example:
   ```python
   import re, pathlib
   from playwright.sync_api import sync_playwright
   svg = pathlib.Path("logo.svg").read_text()
   svg = re.sub(r"<svg ", '<svg width="600" height="600" ', svg, count=1)
   pathlib.Path("_logo.html").write_text(f'<body style="margin:0;background:transparent">{svg}</body>')
   with sync_playwright() as p:
       b = p.chromium.launch(args=["--no-sandbox"]); pg = b.new_page(device_scale_factor=2)
       pg.goto(pathlib.Path("_logo.html").resolve().as_uri())
       pg.query_selector("svg").screenshot(path="logo.png", omit_background=True); b.close()
   ```
   Skip if the logo is already a transparent PNG.
4. **Write `inputs.json`.** Shape:
   ```json
   {
     "brand": {"font": "Calibri, Arial, sans-serif", "logo_png": "logo.png",
               "colors": {"dark": "", "accent": "", "accent_deep": "", "text": "", "white": "#FFFFFF",
                          "panel": "", "muted": "", "body": "", "rule": "", "on_dark": ""}},
     "output": {"dir": "frames", "width": 595, "height": 842, "make_pdf": true, "pdf_name": "lead-magnet.pdf"},
     "content": {
       "eyebrow": "", "title": "", "title_highlight": "", "subtitle": "",
       "audience_badge": "", "section_label": "",
       "intro": ["Paragraph.", [{"text": "Bold lead", "bold": true}, {"text": " then normal text."}]],
       "items": [{"number": "01", "label": "", "headline": "", "headline_highlight": "",
                  "hook": "", "body": ["", ""], "stat_big": "", "stat_caption": ""}],
       "final_cta": {"heading": "", "body": "", "button": "", "tagline": ""}
     }
   }
   ```
   Body paragraphs accept a plain string or a list of `{text, bold}` segments for inline bold.
5. **Generate the frames.** Write (or reuse) a small script that reads `inputs.json` and emits one SVG per page:
   - Cover: logo, eyebrow, title with the highlighted tail in the accent color, subtitle, audience badge.
   - Intro: section label and intro paragraphs.
   - One item page each: number, label, headline with highlighted clause, italic hook, body, and the stat block if present.
   - Closing CTA page: heading, body, button shape with label, tagline.
   Use `<text>` elements with explicit line wrapping (not text converted to paths) so Figma imports editable layers. Let dense item pages grow taller than A4 rather than clipping; tighten the copy if strict A4 is required. If PDF is requested, render each SVG to a page with headless Chromium and merge.
6. **Verify.** Render 2 to 3 frames to PNG and look at them: branding, alignment, nothing clipped. Search the SVGs for em and en dashes (must be zero). Confirm there is exactly one CTA frame.
7. **Deliver.** Save SVGs, PDF, `inputs.json` and README to the chosen folder. In the README, note that fonts map to the brand font only if it is installed in the designer's Figma; otherwise Figma substitutes.

## Output format

Folder listing plus a chat summary: frame count, size, PDF yes or no, fonts used, and any copy that was shortened to fit.

## Quality checks

- Text in the SVGs is editable text, not outlines.
- Zero em or en dashes in the copy.
- Exactly one call to action, on the last frame.
- Every color and font comes from the brand kit.
- Any stat on a page comes from the supplied copy, with its source available.

## Tools worth using

- Figma (import SVG frames; building frames directly through a Figma API connection can hit plan limits on smaller plans, so SVG import is the reliable default).
- Playwright with Chromium for rasterizing and PDF export.

## Pitfalls

- Putting a CTA on every page. It reads as a sales brochure and lowers trust.
- Invented statistics on stat blocks. If there is no sourced number, drop the stat block for that item.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
