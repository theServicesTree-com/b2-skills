---
name: markdown-to-linkedin-post
description: Turns a markdown draft (hot take, founder story, myth-busting, stat, milestone, any short idea) into a LinkedIn-ready post in the author's own voice - three distinct hook variants, scannable one-sentence-per-line body, a comment-driving close, 3 to 5 hashtags, an image brief and a JSON with risk flags and a voice-match score. Never publishes. Use when someone says "LinkedIn version of this", "turn this into a LinkedIn post", "post-ready for LinkedIn" or "linkedin-format this draft".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Markdown to LinkedIn Post

On LinkedIn the first two lines decide everything: they are all anyone sees before "see more". This skill spends most of its effort there, writing three hooks through genuinely different lenses, then formats the body the way the feed rewards (short lines, white space, no links, a question at the end). It matches the author's existing rhythm instead of producing generic AI cadence, and it flags anything that could get the author in trouble. It is a formatter only: it never posts. Every post goes through a human approval step.

## When to use

- A markdown draft or note is ready and needs to become a LinkedIn post.
- After [notes-to-post-drafts](../notes-to-post-drafts/SKILL.md) or [knowledge-to-buyer-journey-content](../knowledge-to-buyer-journey-content/SKILL.md) produced a draft.
- Rewriting a press release, case study or blog post as a social post.

## Inputs

- **Source markdown** (required): file path or pasted text.
- **Brand and author:** whose voice (a person or the company page); a brand-voice document if one exists.
- **Past high-performing posts** by the author (3 to 5), to match rhythm. Ask for them; they matter more than any style guide.
- **Format:** short (150 words or fewer, single hook), medium (150 to 400 words, hook, body and CTA; default), long (400 to 1300 words, narrative).
- **Output path** (default: next to the source, with a `_linkedin` suffix).

## Outputs

- `<name>_linkedin.md`: the post text, copy-paste ready.
- `<name>_linkedin.json`: hook variants, body, hashtags, mention suggestions, character count, recommended post time, image brief, link-in-comment text, engagement questions, risk flags, voice match, pending items.

## Steps

1. **Read the source.** Strip frontmatter. Note the content type (hot take, story, stat, milestone, question) because it decides hook A. Done when the core claim is stated in one sentence.
2. **Load the voice.** Read the brand-voice document and 3 to 5 of the author's best past posts. Note sentence length, use of line breaks, vocabulary and opening patterns. Done when you can describe the voice in 3 traits.
3. **Write three hooks** (first 1 to 2 lines):
   - **A (default):** the lens that best matches the source's intent: a hot take gets a contrarian opener, a founder story a story opener, a stat a stat.
   - **B:** a different lens. If A is a stat, B is a story; if A is a question, B is a claim.
   - **C:** a third lens not yet used (pattern interrupt, story, question).
   Done when the three would read as different posts, not rewordings.
4. **Format the body.**
   - One sentence per line; a blank line after at most 3 sentences.
   - Bold or caps only sparingly; overuse reads as spam.
   - **No links in the body.** Platforms tend to suppress posts with external links; put the link in the first comment and record it in `link_in_comment`.
   - Last line is a comment-driving question ("What's your take?", "Have you seen this play out?") or a soft action ("DM me if you want the framework").
   - 3 to 5 hashtags on their own line after a blank line: 1 broad, 2 or 3 niche, 1 brand tag if one exists.
   Done when the body is under 1200 characters (or the user chose long format) and has no links.
5. **Image brief.** Recommend a type (native carousel, single image, video, text only), dimensions (1200x627 single image, 1080x1080 carousel, 1920x1080 video thumbnail), a 1 to 2 sentence visual concept, and brand colors and fonts. For carousels see [markdown-to-social-carousel](../markdown-to-social-carousel/SKILL.md); for image prompts see [markdown-to-image-prompt](../markdown-to-image-prompt/SKILL.md).
6. **Risk and voice check.**
   - `risk_flags`: unsourced claims, statements that may offend a specific audience, client mentions without permission. Empty array if none.
   - `voice_match`: low, medium or high against the past posts, with a reason if not high.
   - Unresolved `[needs confirmation]` placeholders are deal-breakers: remove them from the body and list them in `pending_approval`.
7. **Save and report.** Write both files. Print: paths, the three hooks, hashtags, the image brief in one line, character count (warn above 1200, the platform maximum is 3000), voice match and the number of pending items.
8. **Hand off for approval.** Pass hook A plus body to [queue-social-posts-for-approval](../queue-social-posts-for-approval/SKILL.md) or your scheduler's draft queue. Never call a publishing API from here.

## Output format

```json
{
  "hook_variants": {"A": "", "B": "", "C": ""},
  "body": "full post text with hashtags appended",
  "hashtags": [],
  "mention_suggestions": [],
  "character_count": 0,
  "recommended_post_time": "Tue-Thu 08:00-10:00 audience time zone",
  "image_brief": {"type": "", "dimensions": "", "concept": "", "colors": [], "fonts": []},
  "link_in_comment": "",
  "engagement_baits": [],
  "risk_flags": [],
  "voice_match": "high",
  "pending_approval": []
}
```

## Quality checks

- The first two lines stand alone and stop the scroll.
- No links in the body; 3 to 5 hashtags.
- Reads like the author, not like an AI deck.
- No pricing, client names or contact details that are not in the source; client mentions need explicit permission.
- Nothing was published.

## Pitfalls

- Hype vocabulary in a professional-direct voice. Match the author.
- A closing question nobody can answer in one line. Make it easy to reply.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
