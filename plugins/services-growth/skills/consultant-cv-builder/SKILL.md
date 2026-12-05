---
name: consultant-cv-builder
description: Converts a structured markdown CV into a polished, brand-styled two-column Word CV for client submission, under the brand of the firm submitting it, with client-submission, internal and anonymised variants and nothing invented. Use when someone says "make a client-ready CV", "branded CV for <consultant>", "consultant profile document", "anonymise these CVs" or "send this CV to the client".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Consultant CV Builder

When a services firm puts people forward for a client engagement, the CVs are part of the pitch. A stack of differently formatted CVs looks like a staffing agency; a consistent, branded set looks like a team. This skill takes each consultant's CV as structured markdown and renders it in one house layout under the submitting firm's brand. It supports anonymised profiles for clients who want blind review, and it never fills a gap with an invented rate, date or certification.

## When to use

- Submitting consultants for a proposal, RFP or staff-augmentation request.
- Producing blinded profiles for a client's review panel.
- Standardising CVs across a bench.

## Inputs

- **CV markdown** following the contract below (missing optional sections are skipped, not errors).
- **Submitting brand:** the firm the CV is sent under (not necessarily the consultant's employer): logo, palette (primary, accent, neutral tint), fonts.
- **Variant:** `client-submission` (default), `internal`, `anonymised`.
- **Photo:** only if a photo path is given in the markdown and the variant allows it.
- **Output path** (default `<consultant-name>-CV-<brand-slug>.docx`, never overwriting).

### Markdown contract

```yaml
---
name: Jane Doe
title: Senior Data Engineer
location: City, Country (open to remote)
email: jane@example.com
phone: "+00 000 000 0000"
linkedin: linkedin.com/in/example
photo: ./assets/photo.jpg        # optional
years_experience: 9
languages: [English, Spanish]
availability: 4 weeks notice
rate_band: "[needs confirmation]"  # never invent
---
## Summary
2 to 4 sentences of plain prose.

## Core Skills
- Python, SQL, Spark
- Cloud data platforms

## Experience
### Lead Data Engineer - Example Corp
*Jan 2023 - Present · Remote*
- Impact bullet with a metric where possible

## Education
- **MS Computer Science**, Example University, 2019

## Certifications
- Cloud Data Engineer Associate (2024)

## Selected Projects
### Project name - client sector
One paragraph, then 2 to 3 outcome bullets.
```

Recognised H2 sections (case-insensitive): Summary, Profile, Core Skills, Skills, Experience, Employment, Education, Certifications, Selected Projects, Projects, Publications, Speaking, Languages, References. Unknown sections render at the end of the main column.

## Outputs

One `.docx` plus a report: path, brand source, page count, open placeholders, sections detected and skipped.

## Layout

1. **Page 1 header strip** (full width, about 110pt tall): submitting firm's logo left (at most 32pt tall); consultant name (heading font, large) and title (body font, accent color) right-aligned; a 4pt accent bar along the bottom edge.
2. **Two columns** below the strip:
   - Sidebar (about 32%): neutral-tint background or a thin accent rule; in order: optional circular photo (75pt), contact, languages, availability, core skills, certifications, education.
   - Main (about 68%): summary, experience, selected projects, publications, then unknown sections.
3. **Main headings:** primary color, heading font, 14pt, small accent underline.
4. **Experience entries:** role bold, company in accent color, dates and location italic on the next line, then bullets; a 0.5pt rule between entries.
5. **Pages 2 onward:** a slim top rule with "Name - Title" in small caps at top left and a small logo top right.
6. **Footer on every page,** centred, 8pt: `Submitted by <firm> | <date> | Page X of Y | Confidential`.
7. **Spacing:** body 10.5pt, line height 1.25, 4pt after paragraphs; headings 12pt before and 4pt after. Margins 0.6in left and right, 0.5in top and bottom.
8. **Font fallbacks:** heading font, then Calibri, then Arial; body font, then Open Sans, then Calibri, then Arial.

## Variants

| Variant | When | Differences |
|---|---|---|
| client-submission | Sending to a prospective client | Full branding, photo if supplied, contact details visible |
| internal | Internal review | "INTERNAL - NOT FOR CLIENT" watermark, full data |
| anonymised | Blind review | Name becomes "Consultant A" (or a supplied alias), photo, email, phone and profile links suppressed, employer names replaced by descriptors such as "mid-size logistics firm" |

## Steps

1. **Parse** frontmatter and body. Warn (do not fail) if Summary or Experience is missing. Done when sections are mapped to sidebar or main.
2. **Resolve the submitting brand.** Done when logo, palette and fonts are set, or a neutral fallback is recorded.
3. **Build the document** with python-docx or your docx tool: page setup, header strip, a borderless one-row two-column table for the columns (with a section break and two-column layout if content overflows), sidebar blocks, main blocks, footer, circular photo if allowed.
4. **Apply the variant.** Anonymisation is deterministic: the same input always yields the same alias (Consultant A, B, C by order if none supplied).
5. **Highlight** every `[needs confirmation]` placeholder in yellow.
6. **Save and report.**

## Quality checks

- Two pages is the target; three is acceptable for 15+ years of experience; four or more triggers a warning to tighten bullets.
- No invented rates, certifications, employers or dates; placeholders stay placeholders.
- Photos only from explicit input; never pulled from social profiles or web search.
- Anonymised output contains no name, contact detail or identifiable employer.
- Consultant consent to share their CV with this client is confirmed.

## Pitfalls

- Inflating titles or metrics to win the bid. The client will check references.
- Sending the internal variant by mistake. The watermark exists for that reason; check the variant before sending.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
