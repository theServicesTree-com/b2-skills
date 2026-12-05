---
name: screenshot-redaction-check
description: Inspects a screenshot before it goes into public content, decides clean, redacted or blocked against a blur-or-leave rubric (names, emails, money, other clients' data, secrets, internal hosts, free-text notes), produces a redacted copy with Pillow when needed, never touches the original, and logs every redaction for review. Use when someone asks "is this screenshot safe to post?", "redact this before LinkedIn", "blur the client names", or as the image gate inside content-outflow-pipeline.
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Screenshot Redaction Check

Product screenshots are the best proof a services firm can post, and the easiest way to leak a client's name, a deal value or an API key. Checking the text of a post does not help: the summary can be perfectly clean while the image behind it shows a real customer table. This skill looks at the pixels, applies one rubric, and either passes the image, produces a redacted copy, or blocks it. When unsure it blocks, because a missed visual costs one post while a leak costs a client.

## When to use

- Any screenshot headed for LinkedIn, a website, a deck or any client-facing channel.
- Inside [content-outflow-pipeline](../content-outflow-pipeline/SKILL.md), for every external recommendation that carries an image.

Internal-only audiences (a "go try this" note to a team that already has access to the data) do not need this gate.

## Inputs

- **Image path:** a local file you can open and view. The check needs a multimodal look at the actual image; metadata or a text-only file API is not enough.
- **Context:** what the post is about, and whose content it is (a person's own name is not redacted on their own personal-brand post).

## Outputs

- **Verdict:** `clean`, `redacted` or `blocked`.
- For `redacted`: a new sibling file `<original-name>-redacted.png` in the same folder, and a redaction log (category and rough screen location of each region).
- For `blocked`: the reason, and a recommendation (ship text-only, or re-shoot with demo data).
- A one-line run summary: image, verdict, reason.

## Rubric

**Blur or black-box:**
- Real people's names: clients, contacts, employees in table rows, dropdowns or "assigned to" fields (unless that name is the subject of the post)
- Email addresses and phone numbers
- Currency figures and financial data tied to a real account: revenue, deal value, salary, invoice amounts
- Other clients' or business units' names and data visible incidentally (a sidebar list, a picker dropdown, a table row that is not the subject)
- API keys, tokens, secrets, connection strings
- Internal IPs, internal-only URLs and hostnames, database identifiers
- Free-text notes and comment panels, which often hold candid internal remarks

**Leave alone:**
- Generic interface chrome: navigation labels, button text, column headers, the product's own branding
- Obvious placeholder data ("Acme Corp", `test@example.com`, lorem ipsum)
- The one name or detail that is the subject of the post
- Aggregate or anonymised metrics with no link to a specific real account

## Steps

1. **Locate and open the image.** View it directly. Done when you have actually looked at the full image, including small text in sidebars and footers.
2. **Classify** every visible element against the rubric. Done when each flagged region has a category and approximate pixel box.
3. **Decide.**
   - Nothing flagged: `clean`.
   - Some regions flagged, and the image still reads as a coherent screenshot once they are covered: `redacted`.
   - Flagged content is pervasive, or the sensitive detail is the subject (a real client's financial table): `blocked`. An image that would be 80% black boxes is not a usable creative.
   When unsure, choose `blocked` over `clean`.
4. **Redact** (only for `redacted`). Black boxes read better for short text fields; blur suits larger areas such as a whole table.
   ```python
   from PIL import Image, ImageDraw, ImageFilter
   im = Image.open(src_path).convert("RGB")
   draw = ImageDraw.Draw(im)
   for (x0, y0, x1, y1) in black_boxes:          # names, emails, keys
       draw.rectangle((x0, y0, x1, y1), fill="black")
   for (x0, y0, x1, y1) in blur_regions:         # larger areas
       region = im.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(20))
       im.paste(region, (x0, y0))
   im.save(redacted_path)                         # <name>-redacted.png
   ```
   Then open the redacted file and look again: check that every region is fully covered and nothing new is exposed at the edges. Done when the second look finds nothing.
5. **Hand off the right path.** `clean`: the original. `redacted`: only the `-redacted` copy, never the original, including in any tool that auto-attaches images from a source folder. `blocked`: no image; tell the caller to ship text-only or re-shoot against demo data.
6. **Report** image, verdict, redaction log or block reason.

## Example

| Screenshot | Verdict | Why |
|---|---|---|
| Knowledge-base editor showing seed content only | clean | No real names or figures |
| Import job showing a real client's name in the page title and a connection string in a debug panel | redacted | Two small regions black-boxed; the post is about the feature, not that client |
| Full-screen export of a client's financial statement to illustrate better reporting | blocked | The sensitive data is the whole image; re-shoot on a demo account |

## Quality checks

- The original file is never overwritten or moved; it remains the internal record.
- Every redacted region is logged so a reviewer can spot-check quickly.
- The image is re-checked whenever it is reused for a different audience or the source image changes.

## Pitfalls

- Trusting the text verdict. A post can pass the text check while its screenshot leaks.
- Blurring small text lightly. Low-radius blur on short strings can be reversed or read; black-box them.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
