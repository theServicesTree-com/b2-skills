---
name: markdown-to-figma-handoff
description: Turns a markdown draft into a Figma file of brand-styled frames (case study, deck, carousel, one-pager or social posts) with color and text styles, labelled image placeholders and a designer-notes frame that acts as the brief, so a designer can do the last-mile polish. Use when someone says "hand this off to design", "Figma version of this", "create Figma frames from this draft" or "get this ready for a designer".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Markdown to Figma Handoff

Designers lose the first hour of every job to copy-pasting text out of a document and asking what goes where. This skill does that hour for them: it lays the content into correctly sized, brand-styled frames, adds the brand's color and text styles, puts a clearly labelled grey box wherever an image or chart belongs, and writes the brief into the file itself. Designers would rather fill an empty box with a clear brief than rip out an AI-generated image, so this skill never inserts stock or generated imagery.

## When to use

- A case study, deck, infographic or set of social posts needs a human designer's polish before publishing.
- Moving a draft from writing to design without a separate briefing meeting.

For a fully generated set of editable frames with no designer, see [lead-magnet-frames](../lead-magnet-frames/SKILL.md).

## Inputs

- **Source markdown** with frontmatter (`title`, `content_type`, `topic`).
- **Brand:** palette (hex), heading and body fonts, logo; optionally the file key of a shared brand library in Figma.
- **Figma access:** a personal access token in an environment variable (for example `FIGMA_API_TOKEN`), plus team and project. Never store the token in a document. If none is available, stop with setup instructions.
- **Frame style** (or let it be inferred): `case-study`, `deck` (1920x1080 per slide), `carousel` (1080x1080 tiles), `one-pager`, `social-posts` (1080x1350 per post).

## Outputs

- A new Figma file named `YYYY-MM-DD <content type> <topic>` in the chosen project.
- Frames populated with text, styles and labelled placeholders.
- A designer-notes frame placed off to the side.
- The file URL.

## Steps

1. **Read the source.** Parse frontmatter; strip it. Done when content type and section list are known.
2. **Resolve brand and access.** Palette, fonts, logo, token, team, project. Done when an authenticated call succeeds.
3. **Choose frame style** if not given:

   | Content type | Frame style |
   |---|---|
   | Case study, whitepaper | case-study (cover, at-a-glance sidebar, body frame per H2) |
   | One-pager | one-pager (single frame, columns if long) |
   | Explainer, hot take | social-posts (one frame per H2) |
   | Visual brief, infographic | carousel (one frame per H2 or chunk, at most 10) |
   | Video script, workshop | deck (one frame per H2 or scene) |

4. **Create the file and styles.** Color styles `Brand / Primary`, `Brand / Secondary`, `Brand / Accent`, `Brand / Text`, `Brand / BG`; text styles `Heading / H1`, `Heading / H2`, `Body`, `Caption`. Use the shared brand library's components if one exists so future brand updates flow through. Note that the public REST API is largely read-oriented: depending on your plan and tooling, creating nodes may need a Figma plugin, a design-tool connector in your session, or an SVG import (see [lead-magnet-frames](../lead-magnet-frames/SKILL.md)). Pick the route that works and say which you used. Done when the file and styles exist.
5. **Generate the frames.** In each frame:
   - Headings as text nodes in `Heading / H1` or `H2`; body in `Body`.
   - Quotes with an accent border.
   - Tables as frames of cells with an accent header row.
   - Images and charts as grey rectangles labelled `[REPLACE: <description from the markdown>]`.
   - `[needs confirmation]` items as yellow text with a comment pointing at them.
   Done when every section of the source appears in a frame.
6. **Write the designer-notes frame** (placed at about x = -2000 so it never collides with deliverables): source location, brand source, list of placeholders with descriptions, list of items needing confirmation, suggested polish steps (for example "add hero image to frame 1", "tighten copy on frame 4", "build the chart on frame 6 from the table in the source"). Done when a designer could start without asking a question.
7. **Report:** file URL, project, frame count, brand source, open confirmation items, and the next step ("assign to a designer; export the polished version as PDF or PNG").

## Quality checks

- Every frame uses the brand styles, not ad-hoc colors.
- No stock or AI-generated images inserted.
- All placeholders listed in the notes frame.
- No client names, pricing or contact details that are not in the source.

## Pitfalls

- Burying the brief in chat instead of the file. The designer opens the file, not the conversation.
- Frames sized for the wrong platform. Confirm the destination before generating.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
