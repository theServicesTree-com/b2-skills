---
name: notes-to-case-study
description: Turns a client engagement's working files (discovery notes, SOW, project plan, closeout report, KPI files, testimonials) into a draft case study - challenge, baseline, approach, deliverables, quantified outcome, metrics and quote - with anonymisation on request, nothing invented, and a report of knowledge gaps the firm should capture on every engagement. Use when someone says "write up the <client> case study", "case study from this engagement", "turn this project into a case study" or "we need social proof for <service>".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Notes to Case Study

A case study is the decision-stage asset: buyers read them when they are choosing, not when they are browsing. Its heart is two numbers, a baseline and an outcome, and most firms discover at write-up time that they never recorded either. This skill pulls everything it can from the engagement's own files, asks once for the rest, refuses to invent, and turns every missing piece into a note on what the firm should capture next time. An anonymised case study is still valuable; the skill will write one rather than give up.

## When to use

- An engagement has closed (or hit a milestone) with results worth showing.
- A proposal or sales conversation needs proof for a specific service.

## Inputs

- **Engagement folder or files** (required): discovery notes, proposal or SOW, project plan, methodology docs, deliverables, closeout report, KPI or dashboard exports, testimonials, account-review notes.
- **Brand voice:** a voice guide or a sample of the firm's published posts.
- **Target reader** (optional, for example "a CMO evaluating AI vendors").
- **Anonymise?** Ask. Suggest anonymising unless a written permission-to-name exists.

## Outputs

- `YYYY-MM-DD_case-study_<engagement-slug>.md` with YAML frontmatter: `title`, `content_type: case study`, `goal: conversion / social proof`, `engagement`, `client_anonymised`, `target_reader`, `sources`, `status: draft`, `created`.
- `YYYY-MM-DD_case-study_<engagement-slug>_kb-gaps.md` if any knowledge-gap field is missing.

## Schema

Field kinds: **kb_gap** means a missing item that should be captured on every engagement (placeholder plus gap report); **doc_specific** means this asset only (placeholder); **auto** means generated.

| # | Field | Description | Where to look | Kind |
|---|---|---|---|---|
| 1 | Title | "<Client or industry>: <outcome in 8 to 12 words>" | Folder name, outcome notes | doc_specific |
| 2 | Client | Name or anonymised descriptor | Intake docs, contracts | doc_specific |
| 3 | Industry, size, geography | Who they are at a glance | Intake, proposal, SOW | doc_specific |
| 4 | Challenge | The buyer's pain in their words, 2 to 3 sentences | Discovery notes, kickoff deck, RFP response | kb_gap |
| 5 | Baseline | Quantified starting state | Assessment outputs, baseline reports, KPI files | kb_gap |
| 6 | Why they chose us | Over which alternatives, and why | Win-loss debrief, kickoff minutes | kb_gap |
| 7 | Approach | 3 to 5 phases | Methodology docs, project plan, SOW | kb_gap |
| 8 | What we delivered | Concrete artefacts | Closeout docs, deliverable index | kb_gap |
| 9 | Business outcome | Measurable impact in the client's terms, tied to the baseline | Closeout report, ROI calculation, post-engagement survey | kb_gap |
| 10 | Metrics | 3 to 5 specific numbers | Same as 9; dashboards | kb_gap |
| 11 | Quote | 1 to 2 sentences, attributed, approved | Testimonial files, references | doc_specific |
| 12 | What's next | Follow-on or expansion | Account reviews, roadmap | doc_specific |
| 13 | Sources | Files read | | auto |

## Steps

1. **Pick the engagement.** If several exist, list them and ask. Done when one is chosen.
2. **Decide anonymisation.** Done when the user has answered.
3. **Extract each field** using the "where to look" hints; read the 1 to 3 most relevant files per field. Done when each field is extracted or listed as missing with what was searched.
4. **Ask once** for all missing fields in a single question. For genuinely unknowable items (a metric never measured), insert `[needs confirmation: <field>]` rather than blocking.
5. **Check the core.** If there is neither a quantified baseline nor a quantified outcome, tell the user plainly that the draft will be weak before continuing.
6. **Compose** with H2 sections in this order: client snapshot, the challenge, why they chose us, our approach, what we delivered, business outcome, metrics, in their own words, what's next, sources. Voice: match the firm's published tone; direct, specific, no superlatives; use the client's vocabulary rather than marketing copy.
7. **Apply safety rules.** Never invent client names, metrics, quotes or dates. When anonymising, also remove identifying detail ("the only mid-size pharma company in the region" becomes "a mid-size pharma client"). No pricing unless supplied.
8. **Save** the draft and, if needed, the gap report. Each gap entry: what is missing, why it matters beyond this case study, where it should live in the firm's knowledge base, and the shape it should take (for example "a one-page baseline sheet at kickoff").
9. **Report** the path, a 3-sentence summary, and counts of fields extracted, user-supplied and needing confirmation.
10. **Offer conversion:** deck via [client-deck-builder](../client-deck-builder/SKILL.md), document or PDF via [markdown-to-branded-document](../markdown-to-branded-document/SKILL.md), short video via [markdown-to-motion-video](../markdown-to-motion-video/SKILL.md), web page via [publish-markdown-to-wordpress](../publish-markdown-to-wordpress/SKILL.md), or leave as markdown.

## Quality checks

- Structure is problem, approach, quantified result.
- Every number and quote traces to a source file or the user.
- Client approval obtained before publishing a named case study or quote.
- Anonymised versions contain no identifying detail.

## Pitfalls

- Outcome without baseline ("reduced costs significantly"). Either find the baseline or describe the outcome qualitatively and say so.
- Writing in the firm's sales voice. Case studies persuade through the client's words and numbers.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
