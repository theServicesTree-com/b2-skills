---
name: monthly-content-calendar
description: Builds a month of social content (LinkedIn, Instagram, Facebook or similar) in the brand's own voice - a fixed weekly rhythm, a content-type priority list, a value frame per post, full post copy with hooks, soft CTAs and hashtags, every post grounded in a real source from the firm's knowledge base, with idea-inbox deduplication so nothing is posted twice. Use when someone says "plan my content for <month>", "create a content calendar", "build a month of LinkedIn posts" or "post schedule for next month".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Monthly Content Calendar

A content calendar fails in one of two ways: it runs dry by week two, or it fills up with generic posts that could belong to any firm. This skill avoids both with a fixed weekly rhythm (authority, value, story, proof), a priority list of content types that cost little and land well, and a rule that every post is grounded in something real the firm knows or did. It writes every post in full, ready for review, and keeps a simple log so the same idea is never turned into two posts.

## When to use

- Planning next month's social posts for your firm or a client.
- Turning a backlog of knowledge-base items and ideas into scheduled drafts.
- Inside [content-outflow-pipeline](../content-outflow-pipeline/SKILL.md) for items routed to social.

## Inputs

Ask in one round (at most 5 planning questions plus the setup items):

**Setup**
1. Brand or company name.
2. Voice source: a file or pasted text defining tone, formatting quirks, post structure, vocabulary and story openers. If none, ask for a description.
3. Company context: services, ideal client, positioning, competitors, proof points, lead magnets.
4. Knowledge sources to ground posts in: a knowledge-base folder, an idea inbox, notes, URLs.
5. Output folder.

**Planning**
1. Month and year.
2. Platform(s).
3. Primary goal: authority, lead generation, engagement or awareness.
4. Anchor content: a launch, case study, trend, campaign or event.
5. Frequency: daily or 3 times a week.

## Outputs

`YYYY-MM_<platform>_calendar.md` with:
1. A monthly overview table.
2. Full copy for every post, day by day.

Optionally, drafts queued in a scheduler via [queue-social-posts-for-approval](../queue-social-posts-for-approval/SKILL.md).

## Steps

1. **Read the voice and company context in full.** Note missing sections and work with what exists. Done when you can describe the voice in three traits and name the ideal client's top three pains.
2. **Build the source corpus.**
   - Knowledge base: pick the 8 to 12 most relevant, recent files for the month's goal (skip hidden and system folders). Note each file's path.
   - Idea inbox (if one exists): items with topic, summary, URL and status. **The status field is the duplicate log.** Only draw from `unprocessed` or `approved` items; treat `drafted`, `published`, `rejected` and `discarded` as already spoken for. Use each item at most once in the calendar. Of two near-duplicates, use the stronger and leave the other for later. Skip bare bookmarks with no real content.
   - URLs you actually rely on.
   - Attached creatives: any screenshot or image referenced by a source travels with the post. External screenshots go through [screenshot-redaction-check](../screenshot-redaction-check/SKILL.md) first.
   Done when every planned post can name at least one real source. If the corpus is thin, say so; never invent a source.
3. **Lay out the weekly rhythm.**

   | Day | Category | What goes here |
   |---|---|---|
   | Monday | Authority | Industry breakdown, informative or awareness insight |
   | Tuesday | Value + CTA | Checklist, framework, mini guide, tutorial; ends with a lead magnet or soft CTA |
   | Wednesday | Founder story | Personal opinion, relatable observation, behind-the-thinking |
   | Thursday | Proof | Client story snippet, results, use case, before-and-after, testimonial reference |
   | Friday | Value + CTA | Playbook, checklist, process breakdown, with CTA |
   | Saturday | Founder story | Relatable take on an industry fact, personal stance |
   | Sunday | Authority | Breakdown, contrarian take, trend |

   At 3 posts a week: Monday authority, Wednesday founder story, Friday value + CTA.
4. **Choose content types** in this priority order, mixing across the month and using no type more than twice in a week:

   | # | Type | Effort | Impact |
   |---|---|---|---|
   | 1 | Industry insights | Low | Very high |
   | 2 | Problem-solution posts | Low | Very high |
   | 3 | Case study snippets | Medium | Very high |
   | 4 | Weekly tips, micro guides | Low | High |
   | 5 | Trends and predictions | Low to medium | High |
   | 6 | Common mistakes to avoid | Low | High |
   | 7 | Thought leadership, contrarian takes | Low | Medium to high |
   | 8 | Polls and engagement questions | Low | Medium to high |
   | 9 | Proof, testimonials, before-and-after | Medium | High |
   | 10 | Process breakdowns | Medium | High |

   Effort and impact ratings are starting assumptions; adjust them from your own results.
5. **Assign a value frame** to every post, labelled internally:
   - **Scary:** a disruptive insight, uncomfortable truth or real risk.
   - **Strange:** something framed in a way the audience has not heard; contrarian.
   - **Sexy:** a desirable outcome people want.
   - **Familiar:** a well-known situation from a fresh angle.
   - **Free:** a genuinely useful resource given without a catch.
6. **Write every post.** For each day:
   - **Brief:** one line on what it covers, why it fits the day, and which source it draws on.
   - **Copy** in the brand voice. Must: open with a hook (real scenario, bold statement, provocative question or story opener); follow the voice's formatting rules, otherwise short lines; one idea per line; draw pains and proof from the context and corpus; end with a soft, specific CTA ("Save this before your next campaign", "Curious if you're running into this too"). Must not: sound AI-generated; use filler (leverage, synergy, game-changer, holistic, seamless); sell directly or mention pricing; overuse emoji; end with "What do you think? Drop your thoughts below!"; be vague or motivational; cite a source you did not use.
   - **Format suggestion:** text, carousel (number of slides), image with caption, poll, reel concept. If the source has a real visual, do not default to text. This is planning metadata only; never put it in the post body.
   - **Hashtags:** 5 to 8, broad plus niche, unique per post, appended as a plain line at the end of the body with no label.
7. **Assemble the file.** Overview table: `Date | Day | Category | Post type | Topic or angle | Value frame | Format | CTA type | Sources`. Then the full posts. Add the posting notes below.
8. **Queue drafts (optional)** with [queue-social-posts-for-approval](../queue-social-posts-for-approval/SKILL.md), 09:00 in the audience's time zone on each date, status draft, body containing only the publishable text. Immediately after each draft is created, mark the inbox items it used as `drafted`, so an interrupted run does not reuse them.
9. **Report:** posts created, month, platform, posts that could not be fully grounded, and any screenshots that still need redaction or manual upload.

## Posting notes (starting assumptions)

- Weekend reach on LinkedIn can be high relative to competition; authority and proof posts work well there.
- Monday mornings in the audience's time zone suit authority content.
- Thursday proof posts align with end-of-week decisions.
- Anchor a launch on Thursday (proof) or Tuesday or Friday (value with CTA).

## Quality checks

- [ ] Every post sounds like the brand, not a content tool.
- [ ] No two consecutive posts share a content type; the weekly rhythm holds across all weeks.
- [ ] Every pain point and proof point comes from the context or corpus.
- [ ] Every post ends with a soft CTA.
- [ ] Hashtag sets differ per post.
- [ ] Post bodies contain only publishable text plus hashtags.
- [ ] Every post cites at least one real source; no source used twice; used inbox items marked `drafted`.
- [ ] Posts with screenshots have passed the redaction check.

## Pitfalls

- Filling gaps with generic motivational posts. A thin corpus is a signal to capture more, not to pad.
- Treating a cited screenshot as attached. Check the image actually appears on the scheduled draft.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
