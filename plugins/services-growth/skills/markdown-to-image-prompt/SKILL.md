---
name: markdown-to-image-prompt
description: Turns a visual brief or infographic markdown (key insight, data points, structure, on-image text) into a ready-to-paste image-generation prompt tuned to the target model, with brand colors anchored, a negative prompt where supported, and a plain-English design brief a human can execute in Canva or Figma. Use when someone says "image prompt from this brief", "Midjourney prompt for this", "make a visual for this post", "DALL-E prompt" or "Canva brief from this draft".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Markdown to Image Prompt

Image models are good at mood and composition and still unreliable at exact text and numbers. So this skill splits the job: it writes a model-specific prompt for the image itself, anchored to the brand palette and stripped of AI clichés, and a design brief for the parts that must be exact (headline text, data, labels), which a person lays over the image in a design tool. For typography-heavy infographics the design brief is usually the production route and the generated image is the background or hero.

## When to use

- A social post, blog header, carousel cover or infographic needs a visual.
- After [markdown-to-linkedin-post](../markdown-to-linkedin-post/SKILL.md) or [markdown-to-social-carousel](../markdown-to-social-carousel/SKILL.md) produced an image brief.

## Inputs

- **Source:** markdown with the key insight, data points, suggested structure, section labels and any on-image text.
- **Brand:** palette (hex), mood words from the brand guide (for example minimal, editorial, tech-forward), fonts for the design brief.
- **Target:** a text-to-image model your team uses (descriptive-prose models, keyword-stack models with parameters, or open-weight models with weighted tokens and negative prompts) or `design-brief` only.
- **Aspect:** 16:9, 1:1, 9:16 or 4:5.

## Outputs

- `<name>_image-prompt.txt`: the prompt, ready to paste.
- `<name>_image-prompt.json`: prompt, negative prompt, style references, brand hex codes, aspect, suggested model parameters, on-image text kept out of the prompt.
- `<name>_design-brief.md`: instructions a person can follow in Canva, Figma or similar.

## Steps

1. **Parse the brief.** Extract: key insight (one sentence), data points, visual structure (for example "three columns, before and after"), section labels and the exact on-image text. Done when everything that must be exact is listed separately.
2. **Choose the visual concept.** One idea per image: a metaphor, a scene, or a clean data composition. Name the style explicitly (editorial illustration, isometric line drawing, flat vector, photographic, 3D render). Done when the concept is one sentence.
3. **Write the model-specific prompt.**
   - **Descriptive-prose models:** a paragraph of subject, composition, style, lighting and palette ("editorial illustration, off-white background, deep navy and muted gold accents (hex values), generous negative space at top for a headline").
   - **Keyword-stack models:** comma-separated subject, style and modifiers, with the aspect parameter (for example `--ar 4:5`) and a raw or low-stylization flag if the model has one.
   - **Open-weight models:** structured prompt with weighted tokens for the key elements, plus a negative prompt; suggest steps, guidance scale and sampler as starting values.
   Leave room for text (for example "empty area in the upper third") rather than asking the model to render it. Done when the prompt names subject, style, palette, composition and aspect.
4. **Anchor the brand and ban clichés.** Put hex codes and mood words in the prompt. Add explicit exclusions: no stock-photo poses, no handshakes, no glowing brains or robots, no lens flare, no watermarks, no garbled text, no uncanny faces, no busy compositions.
5. **Write the design brief:** canvas size, layout grid, exact text for each element with font and size, color codes, where the generated image sits, icon or photo search terms, and export settings. Done when a designer could execute it without asking a question.
6. **Save and print** the prompt so the user can copy it directly.

## Quality checks

- Exact numbers and headline text live in the design brief, not only in the prompt.
- Brand colors appear as hex codes.
- No real person's likeness, client logo or trademark is requested.
- Data shown in the final image matches the source exactly.

## Pitfalls

- Expecting the model to spell. Even when it does, check every letter.
- Model syntax drifts between versions; re-check parameter names against the model's current documentation.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
