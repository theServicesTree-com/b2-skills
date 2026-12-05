---
name: markdown-to-branded-document
description: Converts a markdown draft into a brand-styled Word document, print-ready PDF, or self-contained HTML page, choosing structure by content type (case study, whitepaper, checklist, one-pager, FAQ, eBook, landing page) and keeping review placeholders visibly highlighted. Use when someone says "Word version of this", "branded docx from this markdown", "make a PDF of this draft", "HTML page from this markdown", or "turn this into a branded document".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Markdown to Branded Document

Good drafts lose credibility when they arrive as plain markdown or a default Word template. This skill renders the same source into whichever format the reader needs (Word for editing, PDF for sending and printing, a single HTML file for previewing or hosting) in the brand's palette, fonts and logo. It picks the layout from the content type, so a case study gets a cover and an at-a-glance box while a checklist stays one tight page. Anything still awaiting confirmation stays highlighted, so it cannot slip through review unnoticed.

## When to use

- A case study, whitepaper, checklist, one-pager, FAQ or eBook drafted in markdown needs to go to a client or prospect.
- You need an HTML preview or a static page from a markdown draft.

To publish into a CMS instead, use [publish-markdown-to-wordpress](../publish-markdown-to-wordpress/SKILL.md).

## Inputs

- **Source markdown** with optional YAML frontmatter (`title`, `content_type`, `status`, `created`, `description`).
- **Format:** `docx`, `pdf`, `html`, or several.
- **Brand:** palette (primary, secondary, accent, text, background), heading and body fonts with fallbacks, logo, brand-voice notes. Look for a brand folder or [brand-guidelines-deck](../brand-guidelines-deck/SKILL.md) output first. If none exists, use a neutral palette and say so in the report.
- **Audience:** `client-facing` (default), `internal`, `print-handout`.
- **Page size (PDF):** A4 (default), Letter, A5 for eBooks.
- **Output path** (default: next to the source; never overwrite, append `_v2`, `_v3`).

## Outputs

One file per requested format, plus a short report: path, brand source used, page count or file size, and the number of placeholders still open.

## Structure by content type

| Content type | Layout |
|---|---|
| Case study | Cover, an at-a-glance box (industry, geography, key outcome) on page 2 or as an HTML sidebar, section headings, pulled-out result stats |
| Whitepaper | Cover, executive summary, sections, appendix |
| Checklist | Header, numbered list with checkbox shapes, no cover |
| One-pager | Single tight page, no cover, about 600px column in HTML |
| FAQ | H1 then grouped H2/H3 sections |
| eBook | A5, generous line height, no header, footer page numbers only |
| Landing page (HTML) | Full-width hero (title, subtitle, CTA), alternating section backgrounds, sticky in-page nav from H2s |
| Default | Cover plus body |

## Steps

1. **Read and parse.** Load frontmatter into metadata and strip it from the body. Done when content type and title are known.
2. **Resolve the brand.** Note palette, fonts (with fallbacks such as Calibri, Open Sans or Arial, since brand fonts are often not installed), and logo. Done when every style value has a source.
3. **Pick the layout** from the table. Audience tweaks: `client-facing` has a cover and full branding; `internal` drops the cover and adds an "INTERNAL - DRAFT" watermark; `print-handout` uses tight margins, a larger body font and no page numbers on single pages.
4. **Render the requested formats.**
   - **Word:** python-docx or your docx tool. Title and subtitle from frontmatter; H1 to H4, lists, tables and code preserved; heading color from the palette; logo in the header (position per brand guide); footer `Brand name | Page X of Y | date`; first-page header suppressed under a cover; tables with an accent-colored header row.
   - **PDF:** convert markdown to HTML (markdown-it-py or Python-Markdown with tables, footnotes, fenced code, smart quotes), wrap in a branded template, render with WeasyPrint (preferred, predictable CSS paging), headless Chromium (when inline HTML must match a browser exactly) or pandoc with LaTeX (academic style). Template: cover (skip for one-pagers and handouts) with a DRAFT banner if `status: draft`; header with small logo and brand name; footer with page numbers; H1 in primary with an accent bottom border; H2 in secondary; body line-height 1.5; accent table headers with alternating rows; quotes with an accent left border; `@page` margins of 2cm for documents, 1.5cm for one-pagers, 1cm for handouts. Embed fonts. Set PDF metadata (title, author, subject, keywords).
   - **HTML:** one self-contained file: logo base64-inlined, CSS inline, no JavaScript dependencies (a Google Fonts link is acceptable; it degrades to fallbacks offline). Include title, description, Open Graph and Twitter Card meta; palette as CSS custom properties; reading column 720px (article) or 1100px (landing page); body 18px with line-height 1.6; H2 with an accent left border; pull-quote styling; tables that scroll horizontally on mobile; a print stylesheet; an optional `prefers-color-scheme: dark` block.
   Done when each file opens cleanly.
5. **Keep placeholders visible.** Render every `[needs confirmation: ...]` as yellow-highlighted text (with a dashed border in PDF so it survives printing). Do not strip them.
6. **Report** paths, brand source, page count or size, and open placeholders.

## Quality checks

- The document opens in its target application without warnings.
- Fonts fall back gracefully where the brand font is missing.
- Cover only where the content type warrants it.
- Placeholders highlighted and counted.
- No pricing, client names or contact details that are not in the source.

## Pitfalls

- Overwriting a reviewed version. Always increment the filename.
- Treating the HTML print stylesheet as the production PDF. It is a quick fallback; render the PDF properly for anything client-facing.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
