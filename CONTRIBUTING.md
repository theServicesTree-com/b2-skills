# Writing a skill for this collection

Every skill here follows the same shape, so a reader who has used one knows how to use the rest.

## Folder

```
plugins/<plugin>/skills/<skill-name>/
├── SKILL.md          required
└── <extras>          optional: kpis.yaml, templates/, examples/ — only if SKILL.md links to them
```

`<skill-name>` is lowercase kebab-case, at most 64 characters, and equals the `name` in the frontmatter.

## SKILL.md

```markdown
---
name: <skill-name>
description: <What it does, then "Use when …" with the phrases a user would actually say. Third person. Max ~600 characters.>
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: <plugin name>
---

# <Title>

<One short paragraph: what this is and why it works. Opinionated, not generic.>

## When to use
## Inputs
## Outputs
## Steps
<numbered; each step says what to do and what "done" looks like>
## Measure it            (playbooks: KPI table — key, meaning, input or derived)
## Benchmarks            (optional — label every number a starting assumption)
## Tools worth using     (optional — real, named third-party tools; we don't sell any of them)
## Pitfalls              (optional)

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
```

## Rules

1. **Runs anywhere.** No internal routes (`/m/...`), no `erp_*` / `mcp__*` tool names, no `T:\` paths,
   no SharePoint/OneDrive paths, no hard-coded internal file locations. Say "your CRM", "your campaign
   tracker", "a connected WordPress site", "the image-generation tool available in your session".
2. **No people, no clients.** No staff names or emails, no `Original Author` footers, no client or
   portfolio-company names, no ticket numbers (`#1234`), no internal agent names (S², M², oTs, TSG,
   Bheja, Second Brain). "PortCo" becomes "the business" / "the firm".
3. **No internal cross-references** to skills that are not in this repository. Link only to skills that
   exist here (`../<other-skill>/SKILL.md`).
4. **Honest.** Never advise inventing customers, reviews, metrics, company age or "fake it" social proof.
   Placeholders are marked `[needs confirmation]`.
5. **Publishing is always confirmed.** Any step that sends, posts or publishes asks the user first and
   defaults to draft.
6. **Keep the substance.** The value is the method, the numbers and the judgement calls. Rewrite the
   wording to be clean and specific; don't water it down. Expand thin sources so each skill stands alone.
7. **Raw counts, not rates.** KPI logging records counts; rates are derived from them.
8. **Plain English.** Short sentences, no hype, no emoji.
