---
name: notes-to-post-drafts
description: Turns a queue of raw captured notes (meeting takeaways, emails, articles saved, voice memos, diary entries) into a small number of strong post drafts - clusters similar notes by topic, scores clusters by engagement potential, source diversity and recency, caps the number of drafts to the posting cadence, dedupes against recent drafts, and marks each note as drafted. Use when someone says "draft posts from my notes", "turn this week's notes into LinkedIn drafts", "what can I post from my diary" or "process my idea inbox".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Notes to Post Drafts

The people with the most to say are usually too busy to post. They do capture things: a line from a client call, a saved article, a thought in the car. This skill turns that pile into a few drafts worth reviewing. It groups notes that are about the same idea (three notes on one theme make a better post than three thin posts), ranks the groups, writes only as many drafts as you will actually post this week, and records which notes went into which draft so nothing is used twice.

## When to use

- A weekly pass over captured notes, a diary or an idea inbox.
- Inside [content-outflow-pipeline](../content-outflow-pipeline/SKILL.md) or before [monthly-content-calendar](../monthly-content-calendar/SKILL.md).

## Inputs

- **The notes queue:** each note with an ID, topic, summary, angle, source (meeting, email, article, voice memo), captured date, optional URL and author, and a status (`unprocessed`, `drafted` and so on).
- **Config:**
  - `cadence_per_week` (posts you will publish per week; default 3)
  - `cluster_similarity_threshold` (default 0.75)
  - `platform` (default LinkedIn)
  - `buyer_journey_stage` (default exploration)
  - voice: a voice guide or reference posts
- **Output folder** for drafts.

If the config is missing or malformed, stop and say so rather than guessing.

## Outputs

- One draft per selected cluster: `drafts/YYYY-MM-DD_<slug>.md` with frontmatter:
  ```yaml
  ---
  generated: <today>
  source_item_ids: [<note ids>]
  topic: <cluster topic>
  status: pending-review
  ---
  ```
- Each source note marked `drafted` with the draft's path.
- A structured summary for the caller:
  ```yaml
  drafts_written: 1
  drafts:
    - path: drafts/2026-05-26_show-and-tell.md
      hook: "Three things I tried this week..."
      topic: "The cheap, informal version usually beats the elaborate one"
      sources_summary: "meetings x2, email x2"
      source_item_ids: [142, 143, 150, 151]
      cluster_score: 8.8
  remaining_unprocessed: 15
  remaining_unprocessed_titles: ["..."]
  ```

## Steps

1. **Load config and voice.** Done when cadence, threshold, platform, stage and voice are set.
2. **Read unprocessed notes.** Only `unprocessed` items. Done when the list is loaded (an empty list ends the run with an empty summary).
3. **Dedupe against recent drafts.** If a note is more than 0.85 similar to a note already drafted in the last 14 days, and that draft is still `pending-review`, append it as an extra source to that draft instead of starting a new one.
4. **Cluster** remaining notes by topic similarity at the configured threshold (embeddings or careful reading both work; state which). Single-note clusters are valid. Done when every note belongs to one cluster.
5. **Score each cluster** on three components, each 1 to 10, averaged:
   - Engagement potential: a sharp, specific angle the audience cares about.
   - Source diversity: several independent sources (a meeting plus an email plus an article) beat one.
   - Recency: newer notes score higher.
6. **Cap** to the top N clusters, where N = ceil(cadence_per_week / 7 x days covered), minimum 1, maximum 5 per run. Done when the shortlist is fixed.
7. **Draft each cluster** for the platform and stage, in the voice, using the cluster's notes as source material. Stance by source type: when a note comes from a competitor, push back or contrast; when it comes from a respected practitioner, amplify and extend with your own take. Follow the formatting rules in [markdown-to-linkedin-post](../markdown-to-linkedin-post/SKILL.md) for LinkedIn. No invented facts or client names.
8. **Write the draft files and mark notes** `drafted` with the draft path, one note at a time immediately after its draft is saved, so an interrupted run leaves a consistent state.
9. **Return the summary** (no email, no publishing). Approved drafts go to [queue-social-posts-for-approval](../queue-social-posts-for-approval/SKILL.md).

## Quality checks

- Number of drafts matches the cadence cap.
- Every draft lists its source note IDs.
- No note appears in two drafts.
- Re-running the same day processes only notes still `unprocessed`.

## Pitfalls

- Drafting every note. A pile of thin posts trains the audience to scroll past.
- Clustering too loosely, so one draft tries to make three points. Raise the threshold.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
