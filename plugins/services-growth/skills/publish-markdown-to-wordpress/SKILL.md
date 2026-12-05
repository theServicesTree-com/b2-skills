---
name: publish-markdown-to-wordpress
description: Publishes a local markdown file to a WordPress site as a post or page - clean HTML conversion, local images uploaded to the media library, categories and tags resolved, the active page builder detected before writing - and always creates a draft unless the user explicitly confirms publishing. Use when someone says "md to WordPress", "publish this markdown", "post this to our site", "upload this draft to WordPress" or "push this .md to <site>".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Publish Markdown to WordPress

Copying a markdown draft into the WordPress editor by hand loses formatting, leaves images pointing at someone's laptop and invites the classic mistake of hitting Publish on a half-reviewed post. This skill does the move cleanly: it converts the markdown to HTML WordPress renders well, uploads every local image and rewrites the links, resolves categories and tags, checks which page builder the site uses before writing anything, and creates a draft. Publishing is a separate, explicit yes.

## When to use

- A blog post, case study, press release or landing-page copy drafted in markdown needs to go onto a WordPress site.
- The same content needs to go to more than one site.

For a designed multi-section page, use [website-page-builder](../website-page-builder/SKILL.md). For a course, use [markdown-to-lms-course](../markdown-to-lms-course/SKILL.md).

## Inputs

- **Markdown file** (ask for the path if not given). YAML frontmatter fields `title`, `slug`, `categories`, `tags`, `status`, `excerpt`, `featured_image` are used as defaults.
- **Target site:** a WordPress site you can reach through the REST API, a WordPress connector or MCP server. List the connected sites and confirm; never assume.
- **Post or page.**
- **Title** (default: the first H1).
- **Status:** `draft` (default) or `publish`.
- **Optional:** categories, tags, featured image, slug, excerpt.

## Outputs

One post or page on the target site, and a report with the ID, edit URL (`<site>/wp-admin/post.php?post=<id>&action=edit`) and front-end or preview URL.

## Steps

1. **Read the file.** Done when the title and body are separated from the frontmatter.
2. **Confirm the target and options in one batch:** site, post or page, status, title, categories and tags. Done when confirmed.
3. **Convert to HTML.** Preserve headings, lists, tables (native `<table>`), code (`<pre><code class="language-xxx">` so highlighting plugins pick it up), blockquotes, links and images. Strip frontmatter. Do not let the post repeat the title as an H1 if the theme already prints it.
4. **Upload local images.** For each `![alt](./path.png)`, upload to the site's media library, keep the alt text, and replace the `src` with the returned URL. Done when no local paths remain.
5. **Resolve taxonomy.** Look up named categories and tags; create missing ones only if the user named them. Never invent categories, tags, authors or featured images that were not requested.
6. **Detect the page builder** from the active plugins before writing. Do not assume.

   | Builder | How to write content |
   |---|---|
   | Gutenberg (block editor), Classic Editor | Write HTML to `content`; Gutenberg wraps it in a classic block |
   | Elementor | HTML in `content` is ignored on builder pages; for posts that are not built with Elementor, `content` works. For builder pages, write `_elementor_data` (see [website-page-builder](../website-page-builder/SKILL.md)) |
   | Shortcode builders (Divi, WPBakery, theme builders) | Wrap content in the builder's text or column shortcodes, or write a plain post if the builder is not enabled for posts |

   Also note stale plugins (very old versions of sliders, form plugins, backup plugins) and flag them to the user as a security risk before content work.
7. **Create the post or page** with title, HTML, status, categories, tags, slug, excerpt and featured media. If a request times out, look the item up by slug before retrying, so you do not create duplicates.
8. **Report** the ID, edit URL and preview URL. Offer: switch draft to published (only on explicit confirmation), add a featured image, or push the same content to another site.

## Access conventions

- Use a dedicated WordPress user for automation (for example `automation-bot`) with an Application Password, not a person's own admin account. It gives a clean audit trail and one credential to revoke.
- Always use `https://` site URLs; many hosts strip the Authorization header on plain HTTP, which shows up as a 401.
- Application Passwords are displayed with spaces; strip them before sending.
- Keep credentials in a secrets store or environment variables. Never commit a file of site credentials to a repository.

## Quality checks

- Created as a draft unless the user explicitly said publish.
- Every image renders from the site's media library and has alt text.
- Headings, tables and code display correctly in the preview.
- No client names, contact details, credentials or pricing that are not in the source.

## Pitfalls

- Writing HTML into `content` on an Elementor-built page and wondering why nothing changed.
- Retrying a timed-out create and ending up with two drafts.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
