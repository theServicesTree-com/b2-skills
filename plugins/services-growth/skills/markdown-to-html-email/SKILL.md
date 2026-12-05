---
name: markdown-to-html-email
description: Converts a markdown draft (newsletter, announcement, outreach, NPS or referral ask) into a brand-styled, responsive HTML email with table layout and fully inlined CSS, a plain-text alternative, A/B subject lines, a preheader, ESP-specific merge tags and compliance footer placeholders. Use when someone says "convert this to an email", "HTML email from this draft", "newsletter HTML", "Mailchimp version of this" or "send-ready email".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Markdown to HTML Email

Email HTML is stuck in a different decade from web HTML: Outlook ignores flexbox and grid, Gmail strips `<style>` blocks, and an email without a plain-text part is more likely to land in spam. This skill builds emails the way that still works everywhere: tables, inline styles, bulletproof buttons, a hidden preheader and a plain-text twin. It also writes the parts that drive opens (two subject lines and the preheader) and never lets an email go out without an unsubscribe link and a postal address.

## When to use

- A newsletter, announcement, 1:1 outreach email or short transactional ask (NPS, referral, reference call) is drafted in markdown.
- You need a version importable into Mailchimp, SendGrid, Outlook or another ESP.

## Inputs

- **Source markdown** (required).
- **Brand:** palette, fonts, logo, optional 600x200 header banner, standard signature block, social icons.
- **Email type:** `newsletter` (default, multi-item), `announcement` (single item with banner), `outreach` (1:1, plain style), `transactional` (short, one action).
- **Target ESP:** `mailchimp` (default), `sendgrid`, `outlook`, `generic`. Affects merge-tag syntax.
- **Sender details for the footer:** contact line, physical address. Placeholders are inserted if missing.

## Outputs

- `<name>_email.html`: responsive HTML, all CSS inlined.
- `<name>_email.txt`: plain-text alternative.
- `<name>_email.json`: subject variants, preheader, ESP, merge tags used, recommended send time, clients designed for.

## Steps

1. **Read the source.** Parse frontmatter (title, type, audience) and strip it. Done when the main message and CTA are clear.
2. **Load the brand.** Palette, fonts with web-safe fallbacks (Arial, Helvetica), logo, header image. Done when every color in the email has a source.
3. **Write two subject lines and a preheader.** Subjects A and B take different angles (benefit vs curiosity, for example). The preheader (about 80 characters) is the inbox snippet after the subject and is nearly as important. Done when all three are under the usual truncation lengths (about 50 characters for subjects on mobile).
4. **Build the HTML with tables.**
   - Outer `<table role="presentation" width="100%">` with the brand background; inner container 600px max, centred.
   - Hidden preheader at the very top: `display:none; max-height:0; overflow:hidden;`.
   - Header: logo (position per brand guide) and optional banner.
   - Body: headings in the brand font with fallback; body text 16px, line-height 1.5; lists, quotes and tables inline-styled; images with a `width` attribute, `display:block`, `border:0`, `outline:none`, and alt text.
   - Buttons: bulletproof (a background-colored table cell around the link) with a VML fallback for Outlook.
   - Footer: sender contact line, linked social icons, unsubscribe link, physical address.
5. **Lay out by type.**
   - Newsletter: theme intro, one featured item, 3 to 5 short items, CTA, footer; items separated by a rule in the brand accent.
   - Announcement: hero banner, one body section, one clear button, footer.
   - Outreach: no banner or newsletter chrome; plain style with a signature. It should feel 1:1.
   - Transactional: very short, a single action.
6. **Inline all CSS** with a tool such as premailer or juice. No `<style>` blocks remain. Done when a search for `<style` returns nothing.
7. **Merge tags per ESP.**

   | ESP | First name | Unsubscribe |
   |---|---|---|
   | Mailchimp | `*\|FNAME\|*` | `*\|UNSUB\|*` |
   | SendGrid | `{{first_name}}` | `{{unsubscribe}}` |
   | Outlook | plain merge fields | manual link |
   | Generic | `[FIRST_NAME]` | `[UNSUBSCRIBE_URL]` |

8. **Plain-text alternative.** Strip the rendered HTML: keep paragraph breaks, bullets as `- `, links as `text (url)`.
9. **JSON and report.** Recommended send times as starting assumptions: newsletters Tuesday or Thursday 9am, announcements Tuesday 11am, outreach Monday to Wednesday 10am, in the audience's time zone. Print the file paths, subject variants, preheader, word count and reading time, brand source, and any `[needs confirmation]` placeholders still present (these must be filled before sending).

## Quality checks

- Renders in Gmail, Outlook (desktop), Apple Mail and mobile webmail; test with a rendering tool or by sending test emails.
- No flexbox or grid; no `<style>` blocks.
- Every image has alt text and is hosted at a public URL (upload to your website's media library or a CDN first).
- Unsubscribe link and physical address present (anti-spam law in most markets requires them).
- No names, prices or claims beyond the source.
- Nothing is sent by this skill; the user sends or schedules it in their ESP.

## Pitfalls

- An image-only email. Many clients block images by default; the message must survive without them.
- Leaving the preheader empty, so the inbox shows "View in browser".

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
