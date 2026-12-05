---
name: content-outflow-pipeline
description: Runs a queue of approved knowledge items (shipped work, client wins, lessons, field notes) through a fixed content pipeline - duplicate check, post-worthiness verdict, audience and channel routing, screenshot redaction for anything external - and dispatches each survivor to the right producer skill, with a per-brand run summary. Use when someone says "run the content pipeline", "turn this week's approved items into content", "sweep the idea inbox" or "what from our knowledge base should we post".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Content Outflow Pipeline

Firms that capture knowledge well end up with a different problem: a long list of approved items and no consistent way to decide what becomes content, where it goes, and whether the screenshot in it leaks a client's name. This skill is that consistent way. Every item passes the same gates in the same order: is it a duplicate, is it worth posting, who is it for and in what format, is the image safe to show outside. Only then does it reach a producer. The item's status field is the only state the pipeline keeps, so running it twice just finds nothing new the second time.

## When to use

- A scheduled or weekly sweep of an idea inbox, knowledge queue or "things we shipped" list.
- Processing one specific item that someone approved for marketing.
- Running the pipeline across several brands or business units, each reported separately.

## Inputs

- **The queue:** any list or table where each item has an ID, brand or business unit, topic, summary, angle, optional raw excerpt, optional screenshot path, and a status. Suggested statuses:

  | Status | Meaning | Set by |
  |---|---|---|
  | `unprocessed` | Captured, not yet reviewed | Capture |
  | `approved` | A person approved it into the knowledge base | Human |
  | `rejected` | Duplicate of something already captured | Duplicate check |
  | `discarded` | Approved, but not worth turning into content | Worthiness check |
  | `drafted` | A producer has written content from it | Producer |
  | `published` | Content went live | Publisher |

- **Scope (optional):** one brand, or one item ID. With no scope, sweep every brand you can see, but confirm first if that is many brands, because every gate runs per item.
- **The knowledge base file tree** (for duplicate checks) and **local file access** for screenshots.

## Outputs

A structured summary per brand (never merged into one total):

```yaml
brand: <name>
date: <run date>
items_swept: 0
post_worthy_yes: 0
post_worthy_no: 0
routed:
  - item_id: <id>
    hook: "<topic>"
    audiences: [external-linkedin, internal-team]
    image_verdict: clean | redacted | blocked | n/a
    dispatched:
      - producer: monthly-content-calendar
        result: "<draft id or path>"
      - producer: PENDING (no producer for internal enablement yet)
discarded:
  - item_id: <id>
    reason: "<one line>"
rejected_as_duplicate:
  - item_id: <id>
    matched: "<other item id or file path>"
```

Optionally a digest email per brand to its owner; skip brands with nothing routed; a failed email never stops the sweep.

## Steps

1. **Resolve scope.** One brand, one item, or all visible brands (confirm if many). Done when the brand list is fixed.
2. **Pull the working set:** items at `approved` for each brand. Items at any other status are not this run's concern. Done when each brand has its list (possibly empty).
3. **Duplicate check (always first).** For each item, compare its topic, summary and angle against the brand's entire item history at every status, and against the knowledge base file names. Read a file's contents only when names alone cannot settle it.
   - Same underlying story with the same specifics (same fix, feature, event or numbers): duplicate. Set `rejected` and record what it matched.
   - Similar topic with materially new information (an updated metric, a genuine follow-up): not a duplicate; note it as a sequel.
   - No meaningful match: not a duplicate.
   This is a mechanical "already captured?" check, not an editorial one. Never delete; only change status. Never move a `rejected` item back without a person deciding.
4. **Worthiness.** Run [content-post-worthiness-check](../content-post-worthiness-check/SKILL.md). "No" sets `discarded` with a one-line reason; "yes" leaves the status at `approved`.
5. **Route.** Run [content-channel-router](../content-channel-router/SKILL.md) to get one or more audience, channel, format and producer recommendations per item. An item may fan out.
6. **Screenshot gate (external audiences only).** For each recommendation with an external audience where the item carries a screenshot, run [screenshot-redaction-check](../screenshot-redaction-check/SKILL.md).
   - `clean`: use the original image.
   - `redacted`: use the `-redacted` copy, never the original.
   - `blocked`: proceed text-only and note why.
   Internal-only recommendations skip this gate. Never skip it for an external one; it is the step that prevents a confidentiality leak.
7. **Dispatch.**
   - LinkedIn and social: [monthly-content-calendar](../monthly-content-calendar/SKILL.md) or [notes-to-post-drafts](../notes-to-post-drafts/SKILL.md), passing hook, theme, body and the safe image path (or none).
   - Long-form or evergreen (guide, case study, whitepaper, framework): run step 8.
   - Client email: [markdown-to-html-email](../markdown-to-html-email/SKILL.md). Video with demoable material: [short-form-reel](../short-form-reel/SKILL.md).
   - Channels with no producer yet (for example internal enablement notes): record `PENDING`. Do not force-fit them into another producer.
8. **Buyer-journey match for long-form items.** Decide which stage the content naturally fits (trigger, exploration, evaluation, decision, onboarding, retention, advocacy, humanizing), shortlist the content type from [buyer-journey-content-types.md](../knowledge-to-buyer-journey-content/buyer-journey-content-types.md), and dispatch to [knowledge-to-buyer-journey-content](../knowledge-to-buyer-journey-content/SKILL.md) (or [notes-to-case-study](../notes-to-case-study/SKILL.md) / [notes-to-blog-post](../notes-to-blog-post/SKILL.md) where they fit), passing what is already known so it does not re-ask. A shipped feature usually reads as exploration ("what's new", "101"); one with a concrete before-and-after metric and a named beneficiary is decision material. If nothing fits cleanly, record `PENDING (no matching content type)` with the reason. These producers are interactive and may wait for a person; do not report them as done until they finish.
9. **Aggregate** the per-brand summaries, send digests if wanted, and return the summary.

## Quality checks

- Duplicate check ran on every item before anything else.
- No external recommendation with an image skipped the screenshot gate.
- `PENDING` used honestly where no producer exists.
- The status field is the only state; no side files tracking "last run".
- Only producers move items to `drafted`; this pipeline never marks anything published.

## Pitfalls

- Treating `rejected` and `discarded` as the same. They record different gates: duplicate versus not worth posting.
- An unscoped sweep across many brands without warning; every gate multiplies.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
