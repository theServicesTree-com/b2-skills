---
name: knowledge-to-buyer-journey-content
description: Turns a services firm's knowledge base (strategy docs, playbooks, training material, meeting notes) into a draft content asset for a chosen stage of the buyer journey - trigger, exploration, evaluation, decision, onboarding, retention, advocacy or humanizing - using a field schema per content type, extracting from the firm's own material, asking once for the rest, and logging knowledge gaps. Use when someone says "turn our notes into content", "what content should we make for <stage>", "write a hot take / FAQ / maturity model / onboarding guide from our knowledge base" or "content for every stage of the funnel".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Knowledge to Buyer-Journey Content

A services firm's best marketing material is already written; it is just sitting in playbooks, proposals and meeting notes. This skill is one method for turning that material into any of about 150 content types, each mapped to the moment in the buyer's journey where it does the most work: a hot take to get attention, a maturity model while they compare options, a case study when they decide, a 90-day guide once they sign. Every content type gets a small schema of required fields. The skill fills each field from the firm's own files, asks once for what is missing, never invents, and records which gaps the firm should capture permanently.

## When to use

- Planning content that covers the whole journey, not only top-of-funnel posts.
- Producing a specific asset (FAQ, framework, checklist, onboarding guide, NPS campaign) from existing material.
- Auditing which stages have no content at all.

For the two most common assets there are dedicated skills: [notes-to-blog-post](../notes-to-blog-post/SKILL.md) and [notes-to-case-study](../notes-to-case-study/SKILL.md).

## Inputs

- **Knowledge source** (required): a folder or set of documents.
- **Brand voice:** a voice guide or samples of published content.
- **Stage and content type:** pick from [buyer-journey-content-types.md](buyer-journey-content-types.md), or give a stage and let the skill suggest types the knowledge source can support.
- **Topic** (optional): otherwise suggested from the source.
- **Target reader** (optional): overrides the default persona for tone and level.

## Outputs

- `YYYY-MM-DD_<content-type>_<slug>.md` with frontmatter: `title`, `stage`, `content_type`, `topic`, `target_reader`, `sources`, `extracted_fields`, `user_supplied_fields`, `needs_confirmation`, `kb_gaps`, `status: draft`, `created`.
- `YYYY-MM-DD_<slug>_kb-gaps.md` if any knowledge-gap field is missing.

## The method

**1. Define a schema for the content type.** A short table of required fields. Each field has a description, where to look in the knowledge source, what to do if missing, and a kind:
- **kb_gap:** knowledge the firm should hold permanently (a point of view, methodology, baseline data, discovery notes). Missing means a placeholder in the draft and an entry in the gap report.
- **doc_specific:** relevant to this asset only (a title, a CTA). Missing means a placeholder only.
- **auto:** generated (sources list, dates).

**Worked example: contrarian hot take (trigger stage)**

| # | Field | Description | Where to look | Kind |
|---|---|---|---|---|
| 1 | Title | The claim in under 12 words | Points of view, field notes | doc_specific |
| 2 | The claim | One-paragraph statement | Opinion pieces, internal debates | kb_gap |
| 3 | Evidence | 2 to 3 specifics | Trends, benchmarks, project results | kb_gap |
| 4 | Counterpoint | The strongest opposing view, stated fairly | Composed from the evidence | kb_gap |
| 5 | Implication | What the reader should do | Point-of-view docs | doc_specific |
| 6 | Sources | Files read | | auto |

Body order: claim, evidence, counterpoint, implication, sources. Length: under 150 words for LinkedIn, 400 to 600 for a blog. Always steelman the counterpoint.

Build schemas the same way for other types. A maturity model needs levels, criteria per level, self-assessment questions and next steps per level; an onboarding guide needs prerequisites, week-by-week milestones, roles and success criteria.

**2. Extract, ask once, compose.**

## Steps

1. **Pick stage and type.** If only a stage is given, list 3 to 5 types the knowledge source can support well and ask. Done when one type is chosen.
2. **Write or load the schema** for that type. Done when every field has a kind.
3. **Load the voice** and the knowledge source's index or README. Done when you know the firm's vocabulary.
4. **Extract each field:** search the source, read the 1 to 3 most relevant files, extract; otherwise record the field, its kind, what was searched and where it should live.
5. **Ask once** for all missing fields. Unattended runs insert `[needs confirmation: <field>]`.
6. **Compose** in the schema's body order, one H2 per section, in the firm's voice, for the target reader. No invented facts, statistics, client names or prices.
7. **Save** the draft and, if needed, the gap report (per gap: what is missing, why it matters beyond this asset, where it should live, what shape it should take).
8. **Report** the path, a 3-sentence summary, and counts of extracted, user-supplied, needs-confirmation and kb-gap fields.
9. **Offer conversion:** [markdown-to-linkedin-post](../markdown-to-linkedin-post/SKILL.md), [markdown-to-social-carousel](../markdown-to-social-carousel/SKILL.md), [markdown-to-branded-document](../markdown-to-branded-document/SKILL.md), [client-deck-builder](../client-deck-builder/SKILL.md), [markdown-to-motion-video](../markdown-to-motion-video/SKILL.md), [markdown-to-html-email](../markdown-to-html-email/SKILL.md), [publish-markdown-to-wordpress](../publish-markdown-to-wordpress/SKILL.md), or leave as markdown.

## Quality checks

- Every factual statement traces to a source file or the user.
- The asset fits its stage: trigger content provokes, exploration teaches, evaluation compares, decision proves, onboarding enables, retention shows value, advocacy amplifies clients, humanizing shows the people.
- Gap report entries are specific enough to act on.

## Pitfalls

- Making only trigger and exploration content. Decision and onboarding assets often close more business.
- Treating gaps as failures. A gap report after the first few assets is the most useful output; it tells the firm what to write down.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
