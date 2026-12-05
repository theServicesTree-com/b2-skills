---
name: productize-a-service
description: Packages real, repeatable services expertise into a defined offer - a named method, fixed scope, three tiers, a landing page, a proof pack and launch content - so buyers can see exactly what they get. Use when someone says "productize my service", "turn this project into an offer", "package my expertise", "sell this as a fixed-scope product, not a custom project", or "build a landing page and tiers for my consulting".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Productize a Service

A custom engagement is hard to buy: the client cannot see the scope, the price or the outcome until after a long conversation. A productized service fixes that. You take work you have already done more than once, name the method, fix the scope, publish three tiers and back it with honest proof. The buyer experiences a defined offer. The delivery is still your team's hands-on work, and the materials say so.

This skill runs a short discovery interview, then produces the positioning, landing page, launch content and sales collateral for one offer. It never invents customers, metrics, reviews or company history. Where proof does not exist yet, it leaves a marked placeholder.

## When to use

- A firm has delivered the same kind of project two or more times and wants to sell it as a repeatable package.
- Sales calls stall because buyers cannot picture scope or price.
- You want a landing page, tiers and a proof pack for a new service line.

Do not use it to dress up a one-off project as a mature product, or to make a new practice look older or bigger than it is.

## Inputs

Gathered conversationally in Step 1, one cluster per message. Minimum facts before any artifact is generated:

| Cluster | What you must extract |
|---|---|
| The expertise | The repeatable project; the problem solved; the outcome delivered; typical effort and duration |
| The buyer | Title, industry, company size; the trigger event that creates the pain; what they do today instead |
| The offer shape | Fixed-scope engagement, retainer or tiered package; price band; delivery time you can commit to |
| Proof | 1 to 3 past clients you may reference (named only with consent, otherwise anonymized); real metrics; real quotes |
| Brand direction | Modern, technical, conservative or playful; existing logo and colors or a fresh start |
| Naming | A name in mind, or a request for options |

## Outputs

All files go to a local output folder the user chooses, for example `./productized-offers/<offer-slug>/`.

| File | Purpose |
|---|---|
| `00_positioning.md` | Name, tagline, one-liner, elevator pitch, target buyer, pain-to-outcome statement, named method, three tiers, FAQ |
| `01_landing-page.html` | One self-contained HTML landing page |
| `01a_assets/` | Generated images (hero, deliverable-in-use, logo concepts, social cards) or `prompts.md` if no image tool is available |
| `02_linkedin-company-page.md` | Copy for a company page or showcase page, plus manual setup steps |
| `03_social-seed-posts.md` | 8 to 10 launch posts with suggested dates |
| `04_logo-brief.md` | Designer-ready brief plus the generated concepts |
| `05_one-pager.md` | Leave-behind one-pager |
| `06_proof-pack.md` | Case study skeletons, one per reference client |
| `07_blog-seed-posts/` | Three launch articles |
| `08_collateral-on-demand.md` | Index of collateral to generate later, only when a deal needs it |
| `09_publish-log.md` | What was actually published, with IDs and URLs |
| `README.md` | What is in the folder and what this offer is not |

## Steps

1. **Discovery interview.** Open with: "I'll ask a few questions to package your expertise as a defined offer. I'll confirm what I heard before generating anything." Ask one cluster per message and confirm at the end of each.
   - *Expertise:* Which project, or recurring kind of project? What was the client's problem and what outcome did you deliver? How long did it take and roughly what did it cost the client? Which part is genuinely repeatable and which part was one-off?
   - *Buyer:* Who is the ideal buyer (title, industry, size)? What trigger makes them look for help? What are they doing today instead?
   - *Offer shape:* Fixed scope, retainer or tiers? What price band feels right? What delivery time can you commit to?
   - *Proof:* Which clients can we reference? For each, do we have consent to name them, or should we anonymize ("a mid-size logistics firm")? Any real numbers or quotes?
   - *Brand and naming:* Direction, existing assets, name ideas.
   Done when you have output a **Discovery Summary** table and the user has said "confirmed" or given corrections.

2. **Check repeatability.** If the user cannot name at least one repeatable core (the same steps, the same deliverables, delivered more than once), say so plainly and suggest a pilot offer instead. Done when the repeatable core is written down in one sentence.

3. **Naming and positioning.** If no name exists, propose 3 to 5 options across styles: descriptive ("PipelineAudit"), method-named ("The Revenue Reset Method"), brandable ("Northbound"), acronym ("FAST: Forecast, Audit, Stabilize, Tune") and founder-led ("<Founder> & Co. Pipeline Practice"). Give a one-line rationale each and a heuristic note on likely domain availability (do not claim a domain is free unless you checked). Then write `00_positioning.md`:
   - Name and tagline (8 words or fewer), one-liner (25 words or fewer), elevator pitch (60 words or fewer)
   - Target buyer (one sentence) and the pain-to-outcome statement
   - **The method**: name it and break it into 3 to 5 named steps. This is the biggest lever that turns "we do consulting" into "we deliver X". Spend the most thought here.
   - Three tiers (for example Starter / Standard / Strategic) with anchor prices and what each includes and excludes
   - FAQ (8 to 10 questions): "Is this a product or a service?", "How is this different from hiring a consultant?", "What if I need customization?", "What is not included?", refunds, timelines, team size, onboarding.
   Done when the user approves the name, method and tiers.

4. **Visual assets.** Create `01a_assets/` and generate images with the image-generation tool available in your session. If none is available, write the prompts to `01a_assets/prompts.md`.

   | File | Prompt seed | Notes |
   |---|---|---|
   | `logo-wordmark.png` | Clean wordmark of "[Name]" in [typography], [accent color], transparent background | Two variants if possible |
   | `logo-mark.png` | Abstract mark or monogram, [mood words], single color, transparent background | Optional |
   | `hero-illustration.png` | [Buyer persona] using [method] to solve [pain], flat illustration, [palette], 16:9 | Hero image |
   | `deliverable-in-use.png` | The actual deliverable in use, for example a workshop following the method steps, or a report on a desk | Must show the problem being solved. Use placeholder data, never invented metrics |
   | `og-card.png` | 1200x630 share card: name and tagline on accent background | Link previews |
   | `company-cover.png` | 1584x396 cover: tagline and method-step icons | Company page cover |

   Done when every file exists or has a written prompt.

5. **Landing page.** Write `01_landing-page.html`, a single self-contained file that references images in `01a_assets/`. Sections in order:
   1. Hero: the outcome as headline (not the offer name), a description of 30 words or fewer, primary CTA ("Book a 20-minute fit call"), secondary CTA ("See how it works", anchored to the method).
   2. The problem: three bullets in the buyer's own language.
   3. Deliverable in use: the image from Step 4 with a one-sentence caption.
   4. The method: each named step with an icon, title and one sentence.
   5. Proof strip: logos only where consent exists. Otherwise neutral blocks with honest descriptors ("a regional logistics firm"). Never use real company names without permission.
   6. Client reviews: short, rated cards only if real reviews exist. Otherwise leave the section out, or keep it with every card marked `[needs confirmation]`.
   7. Testimonials: 2 to 3 longer quotes with attribution, only from real clients who agreed. Otherwise `[needs confirmation]`.
   8. Pricing: three tier cards with inclusions and a CTA each.
   9. Blog teaser: three cards linking to the seed articles.
   10. FAQ: accordion from the positioning file.
   11. Footer CTA band, then footer with contact, social links, copyright and privacy/terms placeholders.

   Style: one accent color, inline CSS, Google Fonts via `<link>` is fine, minimal vanilla JS only for the accordion, no tracking pixels, mobile breakpoint at 768px, semantic HTML5. Done when the file opens in a browser with every section present.

6. **Company or showcase page copy.** Write `02_linkedin-company-page.md` with the fields the platform asks for: name, URL slug, tagline (120 characters max), About long (2,000 characters max, third person, outcome first, names the method), About short (250 characters max), industry, company size (state the real headcount), headquarters, founding year (the real year the firm or practice started, never an earlier date to look established), 5 to 10 specialties, and a cover brief. Add numbered manual setup steps; most platforms have no public API for page creation. Consider a showcase page under the existing company page if the offer belongs to an established firm. Done when every field is filled or marked `[needs confirmation]`.

7. **Social seed posts.** Write `03_social-seed-posts.md` with 8 to 10 posts, staggered over 4 weeks (2 to 3 per week). Each post: hook line, 3 to 6 short body lines, a question or CTA, and a suggested date. Mix: 2 point-of-view posts ("Why most [X] efforts fail"), 2 method breakdowns, 2 anonymized client outcomes (real ones only), 2 industry observations, 1 to 2 founder posts ("Why I started this"). Done when the file has the full set.

8. **Logo brief.** Write `04_logo-brief.md`: recommend wordmark, lettermark, combination or abstract mark with a reason; 2 to 3 reference brands the user likes (ask); palette with hex codes (primary, one accent, neutrals); one display and one body font, both Google Fonts; five mood words; what to avoid; the generated concept files for the user to pick. Done when the user has picked a concept or deferred.

9. **One-pager and proof pack.** Write `05_one-pager.md`: problem, solution, method, outcomes, price band, proof strip, contact. Write `06_proof-pack.md`: one half-page skeleton per reference client (challenge, approach, outcome, quote). Mark every unsupplied number or quote `[needs confirmation]`. Done when nothing in either file is invented.

10. **Blog seed posts.** Create `07_blog-seed-posts/` with three 600 to 900 word articles in the founder's voice: `01-why-we-built-this.md` (the broken status quo, why now, what we believe), `02-method-deep-dive.md` (each step with an anonymized worked example), `03-client-outcome.md` (the strongest real case from the proof pack, as narrative). Each starts with YAML frontmatter: `title`, `excerpt` (160 characters max), `tags`, `featured_image`. Done when the landing page teaser cards use these excerpts.

11. **On-demand collateral index.** Write `08_collateral-on-demand.md` listing what can be generated when a real prospect needs it: proposal template with tiers pre-filled, discovery deck (see [client-deck-builder](../client-deck-builder/SKILL.md)), ROI calculator, competitor comparison sheet, security and process FAQ, statement of work template. Tell the user: "Ask for any of these when a deal needs one. Generating them all now is waste."

12. **Publish, only with confirmation.** If the user opted out during discovery, write one line to `09_publish-log.md` ("User opted out of publishing; files generated locally") and skip. Otherwise, before any side effect, summarize exactly what will happen ("Upload 6 images and create 1 page and 3 posts as drafts on <site>. Proceed?") and wait for a yes. On a connected WordPress site: confirm the target site, upload images, create the landing page and the three posts with status `draft`, and check slugs contain no internal code names. See [publish-markdown-to-wordpress](../publish-markdown-to-wordpress/SKILL.md). Never auto-publish social posts or create company pages; hand the user the copy and setup steps. Record every action (IDs, URLs, timestamps) in `09_publish-log.md` so a re-run updates rather than duplicates.

13. **README and hand-off.** Write `README.md` listing the folder contents and, explicitly, what this offer is not: no software, no client portal, no automated fulfilment. Delivery is still the team's hands-on work. This keeps the sales conversation honest. End with next steps: register a domain if wanted, set up the company or showcase page, review and publish the drafts, pick a logo concept, schedule the seed posts.

## Output format

Close with a status table in chat:

| Artifact | Status |
|---|---|
| Discovery summary | Done |
| Positioning and method | Done |
| Visual assets | Done / Prompts only |
| Landing page | Done |
| Company page copy | Done |
| Social seed posts | Done |
| Logo brief | Done |
| One-pager and proof pack | Done |
| Blog seed posts | Done |
| Collateral index | Done |
| Published as drafts | Done / Skipped |

## Quality checks

- Every client name, logo, quote, review and metric traces to something the user supplied, with consent where named. Everything else is anonymized or `[needs confirmation]`.
- Founding year, team size and client count are the real figures.
- Generated images show no invented numbers or fake dashboards. If one does, regenerate it without the misleading element; a placeholder is better than a misleading picture.
- The method has 3 to 5 named, ordered steps, and each step maps to work the team actually does.
- Tiers state what is excluded as well as included.
- Nothing was published without an explicit yes, and web content defaults to draft.

## Worked example

A consultant has run three CRM data-cleanup projects for B2B software firms. Discovery confirms the buyer: revenue operations leads at 50 to 500 person software firms, triggered by a missed forecast. The name "PipelinePure" is chosen, with the method "The 4-R Reset: Reconcile, Repair, Reinforce, Report", delivered in 5 days. Tiers: Audit, Reset, and Reset plus monthly retainer. One past client agreed to be named; the other two are anonymized. The company page states the consultant's real start year. The README notes: "This is positioning and collateral for a fixed-scope service. Fulfilment is still hands-on consulting."

## Pitfalls

- Productizing before the work is repeatable. If every past project looked different, sell a paid pilot first.
- Three tiers that differ only in price. Each tier must change scope, speed or access.
- A placeholder that ships. Search the outputs for `[needs confirmation]` before anything goes live.
- If the firm already has productized offers, list them first and avoid overlap.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
