---
name: queue-social-posts-for-approval
description: Queues finished social posts into a social media scheduler (Postiz, Buffer, Hootsuite or similar) as drafts for human approval - maps hook, body, images, date and channel to the scheduler's fields, formats the text as the scheduler expects, supports first-comment threads, and never posts immediately without explicit confirmation. Use when someone says "queue this content", "schedule this post", "add these to the content calendar", "send these drafts to the scheduler" or "post to Postiz".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Queue Social Posts for Approval

The safest place for an AI-drafted post is a draft queue that a person reviews, not a live feed. This skill is the single, content-agnostic path from "post written" to "post waiting for approval in the scheduler": it maps each item to the scheduler's fields, formats the text the way the scheduler expects, attaches images and first comments, and defaults every item to draft. It does not write or edit content; that is the job of the skill that produced the post.

## When to use

- After [markdown-to-linkedin-post](../markdown-to-linkedin-post/SKILL.md), [notes-to-post-drafts](../notes-to-post-drafts/SKILL.md) or [monthly-content-calendar](../monthly-content-calendar/SKILL.md) produced posts.
- Moving approved posts from a document or spreadsheet into a scheduler.

## Inputs

For each item:
- **Hook:** the opening line.
- **Body:** the full text (may already include the hook as its first paragraph, and hashtags at the end).
- **Images (optional):** public URLs only.
- **First comment (optional):** for example the link kept out of the body.
- **Channel:** a connected profile or page in the scheduler. If several exist, list them and ask; there is no safe default.
- **Date (optional):** ISO-8601 in UTC.

Plus scheduler access: an API, a connector or MCP server for your scheduler.

## Outputs

Draft posts in the scheduler and a report: number created, IDs returned, channel per item, link to the drafts view.

## Steps

1. **Collect the items** and validate each: hook and body present, images are public URLs, channel resolved. Done when every item is complete or listed back to the user as incomplete.
2. **List channels** from the scheduler and confirm which profile or page each item goes to. Personal profiles and company pages are different channels; never post to a person's profile without that person's agreement.
3. **Format the text** for the scheduler. Many schedulers take HTML: split on blank lines into paragraphs, wrap each in `<p>...</p>`, replace single line breaks inside a paragraph with `<br/>`. The hook is the first paragraph, not a separate field. Others take plain text; keep line breaks as they are.
4. **Map the fields.**

   | Content | Typical scheduler field | Rule |
   |---|---|---|
   | Hook + body | `content` | One string, formatted as above |
   | Images | `attachments[]` | Public URLs; omit if none |
   | First comment | second item in the post thread | Only if supplied |
   | Date | `date` | ISO-8601 UTC; if none given, a placeholder slot (for example tomorrow 09:00 in the audience's time zone) on a draft |
   | Status | `type` | `draft` by default; `schedule` only when the caller supplied a date and approval; `now` only on explicit confirmation |
   | Channel | channel or integration ID | From step 2 |

5. **Create the drafts**, batching within the scheduler's limits (for example 20 per call). Done when every item has an ID or an error.
6. **Report** counts, IDs, channels and the link to the drafts view. List any item that failed and why.

## Example payload

Shape used by Postiz-style APIs; adapt the field names to your scheduler.

```json
{
  "socialPost": [{
    "integrationId": "<channel id>",
    "date": "2026-06-20T09:00:00Z",
    "type": "draft",
    "shortLink": false,
    "settings": [],
    "postsAndComments": [
      {"content": "<p>Hook line.</p><p>Body paragraph.<br/>Second line.</p>", "attachments": []},
      {"content": "<p>Link in the first comment: https://example.com</p>", "attachments": []}
    ]
  }]
}
```

## Quality checks

- Every item landed as a draft unless the caller passed an approved date.
- Nothing posted immediately without explicit confirmation in this conversation.
- Each item went to the channel the user confirmed.
- The scheduler preview matches the intended line breaks.

## Pitfalls

- Hard-coding a person's profile as the default channel. Ask every time several channels exist.
- Local image paths. Upload images somewhere public first, or attach them in the scheduler by hand.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
