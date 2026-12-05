---
name: website-page-builder
description: Generates an on-brand, multi-section website page (home, services, about, contact, pricing, landing) as a single-file HTML preview plus per-section files, and optionally pushes it to a connected WordPress site as an Elementor draft with each section in its own editable container. Use when someone asks to build, draft, mock up, redesign or publish a website page, a hero, an about-us, a services or a contact page.
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Website Page Builder

A services firm's website pages tend to be built once and never touched, because editing them means waiting on a developer. This skill turns "build a contact page for us" into a finished, responsive preview in the brand's own palette, then, if asked, into a WordPress draft where every section sits in its own Elementor container so the client can reorder and edit it without help. Nothing is hard-coded: brand, page type, sections and target site are all gathered at runtime.

## When to use

- Building or redesigning a home, services, about, contact, pricing or landing page.
- Mocking up a page from competitor references for a pitch.
- Pushing a reviewed page into WordPress as an editable draft.

## Inputs

- **Brand:** name, palette as hex (dark, accent, light neutral, text), heading and body fonts with web-safe fallbacks, logo (SVG or transparent PNG), tagline. From the brand's folder if one exists (see [brand-guidelines-deck](../brand-guidelines-deck/SKILL.md)), otherwise ask.
- **Page type:** home, services, about, contact, pricing, landing, blog index or custom.
- **Sections:** ordered list; start from the defaults below and let the user add, remove or reorder.
- **Content per section:** headlines, sub-copy, bullets, images (URLs or uploaded media), CTAs (label and link).
- **References (optional):** 1 to 2 competitor URLs to mine for structure and topic coverage.
- **Target site (only if publishing):** a connected WordPress site, slug and page title.

## Outputs

| File | Purpose |
|---|---|
| `<brand>-<page>.html` | Single-file preview |
| `sections/01-<section>.html` ... | Per-section HTML for manual paste-in |
| `<brand>-<page>_elementor_data.json` | The Elementor structure pushed to WordPress |
| `<brand>-<page>_meta_payload.json` | Full meta payload, for re-push or update |
| WordPress draft page | Optional; only after explicit confirmation |

## Steps

1. **Identify the brand source.** Ask: "Whose website is this? Point me to the brand's folder and I'll pull logo, colours, fonts, tone and past collateral, or type the details. Anything I can't find becomes a placeholder." Look for brand guidelines, logo files, past decks and proposals. Done when palette, fonts and logo are confirmed.
2. **Pick page type and sections.** Show the default list and ask "Keep all of these, or add or remove anything?"

   **Home (6):** hero (headline, sub, CTA, image cluster, stat badge); services overview (2 to 3 cards); approach (image left, 3-step process right); results (3 to 4 stats and a pull quote on dark background); who we serve (3 audience cards); contact CTA (lede left, form right).

   **Services (10):** hero with breadcrumb; 6 to 8 service cards; spotlight deep dive 1 (split with image); spotlight 2 (flipped); spotlight 3; benefits (6 numbered cards, 2 columns); process (3 or 6 steps); why us (4 stats on dark); industries (pill strip); CTA with primary and secondary buttons.

   **Contact (5):** hero with breadcrumb; main (3 contact channels and a response-time pledge left, inquiry form right); offices (3 cards); FAQ (6 pre-qualifying questions, 2 columns); follow/newsletter CTA on dark.

   **About, pricing, landing, custom:** agree the list interactively from the same primitives (hero, card grid, split, stats, FAQ, pills, CTA).
3. **Gather content per section.** Ask only what each section needs: hero (eyebrow, H1 with one emphasized word, sub, two CTAs, image); service cards (icon, title, one line, 3 to 5 bullets); spotlights (tag, headline, two short paragraphs, 6 checkmark bullets, image); stats (3 to 4 numbers with labels; real numbers only); process (3 or 6 steps); FAQ (4 to 6 pairs); CTA (eyebrow, headline, sub, buttons). If reference URLs were given, fetch them and extract the service taxonomy, benefit framing and FAQ topics, then **rewrite in the brand's voice; never copy text.** Confirm the rewritten copy before building.
4. **Build the single-file preview.**
   - CSS custom properties on `:root` for every palette color (for example `--dark`, `--dark-deep`, `--accent`, `--accent-soft`, `--cream`, `--bg`, `--ink`, `--muted`, `--line`); no hard-coded hex inside section HTML.
   - Google Fonts link for heading and body fonts, with fallbacks (Georgia, system-ui).
   - A fixed top nav in the preview only; it is not part of the WordPress body, because the theme owns header, nav and footer.
   - Section padding defined once: 120px vertical on desktop, 80px on mobile.
   - Breakpoint at 960px: every multi-column grid collapses to one column, vertical padding halves, nav links hide.
   - Hover on every card and button: `transform: translateY(-4px)` and a soft shadow.
   - Hero image cluster: main image top right, accent image bottom left with a brand-colored border, floating stat badge.
   Save `<brand>-<page>.html` and, if wanted, the per-section files. Stop here unless the user asks to publish. Done when the preview opens with no console errors.
5. **Publish only on request, as a draft.**
   1. Confirm the target site by listing connected sites; never assume.
   2. Split the preview into sections, for example with `re.compile(r'(<section[^>]*?>.*?</section>)', re.DOTALL)`.
   3. Scope the CSS: prefix every rule with `.<brand>-<page>-page` and wrap each section's HTML in `<div class="<brand>-<page>-page">`. Put the shared `<style>` block once, inside the first section's widget, before its wrapper.
   4. Build the Elementor data: one container per section, each holding one HTML widget:
      ```json
      {"id": "<8 hex>", "elType": "container", "settings": {"content_width": "full"},
       "elements": [{"id": "<8 hex>", "elType": "widget", "widgetType": "html",
                     "settings": {"html": "<section HTML>"}, "elements": [], "isInner": false}],
       "isInner": false}
      ```
      Generate IDs with `secrets.token_hex(4)`.
   5. Build the meta: `_elementor_data` must be a **JSON string** (`json.dumps(containers)`), not an object; pair it with `"_elementor_edit_mode": "builder"`.
   6. Create the page with `status="draft"`, a title like "<Page> - Draft" and a slug like `<page>-draft`. Never overwrite a live page without explicit confirmation.
   7. Large payloads can time out on slow shared hosts even when the write succeeded. After any timeout, look the page up by slug before retrying.
   8. Report: page ID, preview URL (`https://<site>/?page_id=<id>&preview=true`), Elementor edit link, and a table of container and widget IDs.
   9. Remind the user: open the page in Elementor, click Update once (this regenerates the rendered cache), and set the page template to "Elementor Full Width" to remove the theme sidebar.

## Placeholders

- Missing copy: bracketed prompt, e.g. `[Add your headline here]`.
- Missing image: a neutral stock image URL with a comment marking it for replacement.
- Missing CTA link: `#contact` or `/contact/`, never `#` or `javascript:void(0)`.
- Missing palette: neutral navy `#1a2849`, gold `#c9a96a`, cream `#f7f4ee`, labelled "REPLACE WITH BRAND COLOURS" in a header comment.
- Never leave a section empty.

## Quality checks

- Preview opens with every section visible and no console errors.
- At 960px every grid collapses and there is no horizontal scroll.
- Every CTA has a real link.
- Palette is applied only through CSS custom properties.
- For Elementor: CSS is scoped, the data round-trips through `json.loads(json.dumps(...))`, no header, nav or footer is in the body, and the page exists at the expected slug after creation.
- Stats and client logos are real and approved; competitor copy was rewritten, not copied.

## Pitfalls

- Shipping the preview's fixed nav into WordPress, producing a double header.
- Forgetting the one-time Update click in Elementor, so the front end shows stale or empty content.
- Publishing directly. This skill only ever creates drafts.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
