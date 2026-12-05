---
name: content-post-worthiness-check
description: Judges whether an approved knowledge item (a shipped feature, client win, lesson, event, milestone) is worth turning into public content, on three independent axes - substance and appropriateness, recency and duplication, and a 5-question final filter - and flags bare announcements that need reframing as insights. Use when someone asks "is this worth posting?", "should we share this?", "screen these items for content", or as the worthiness gate inside content-outflow-pipeline.
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# Content Post-Worthiness Check

Most of what a busy firm does is not content. "Fixed a typo in the onboarding email" is work; "Our bulk importer now costs a hundredth of what it did" is a story. This skill makes that call consistently, before anyone spends time writing. It also catches the two ways a post goes wrong: sharing something confidential, and saying the same thing twice. It answers one question only, "should this ever be posted?", and leaves "what should the post say" to the producer.

## When to use

- Screening a queue of approved knowledge items before anyone drafts.
- A one-off "should we share this?" decision.
- Inside [content-outflow-pipeline](../content-outflow-pipeline/SKILL.md), after the duplicate check.

## Inputs

- **Item(s):** topic, summary, angle, and access to the underlying file if the summary is too thin to judge.
- **Recent drafted and published items** for the same brand, to check duplication.
- **Scope:** one item or a sweep of everything at `approved`.

## Outputs

Per item:
- `post_worthy: yes`: left at `approved`, eligible for a producer.
- `post_worthy: no`: set to `discarded` (never deleted, never `rejected`, which is reserved for duplicates caught at capture).
- **Reframe flag:** a "yes" written as a bare announcement ("shipped X", "fixed Y") is flagged as needing reframing as an insight before copy is written.
- **Redaction flag:** a "yes" that mentions a client and needs the name removed or approved.
- A run summary: item, topic, verdict, one-line reason.

## Steps

1. **Load the item.** If topic, summary and angle are not enough to judge, read the underlying file instead of guessing. Done when you can state the item's story in one sentence, or confirm it has none.
2. **Axis a: substance and appropriateness.** Core question: does this increase trust, demonstrate expertise or create value, without exposing confidential information or unnecessary detail?

   **Worth sharing** when it is one of:
   - Educational content (frameworks, best practices, how-tos)
   - A lesson learned (what worked, what did not)
   - A case study (problem, solution, outcome, takeaway; client-approved)
   - An industry insight
   - Research or analysis with your own take added, not a repost
   - A reusable framework or checklist
   - A project outcome told as objective, challenge, solution, result and lesson; never just "finished a project"
   - A skill being developed
   - A new service or capability
   - A measurable success story
   - Business philosophy
   - Event or speaking participation, told as the takeaway rather than the attendance
   - A company milestone
   - A curated resource
   - Informed thought leadership

   **Not worth sharing, however it is framed:**
   - Client-confidential detail: contracts, financials, client lists, pricing, security details
   - Sensitive internal information: strategy, M&A, hiring, salaries, internal conflict, unannounced negotiations
   - Routine updates ("heading into a meeting", "answered emails", "had five calls")
   - Complaints about clients, employees, vendors or competitors
   - Teasers for unfinished products with no concrete announcement
   - Vanity metrics (hours worked, emails sent)
   - Anything written in frustration or anger
   - Proprietary playbooks, pricing formulas or internal automation

   Hard confidentiality is a "no". Something that merely mentions a client is a "yes" with a redaction flag. A bare announcement is not disqualifying; flag it for reframing.
3. **Axis b: recency and duplication.** Compare against the brand's recent drafted and published items. The same underlying story is a duplicate ("no"). A genuine follow-up with new information (an updated metric, a real sequel) is not; note it as a sequel candidate.
4. **Axis c: the 5-question filter.** All five must hold:
   1. Does it provide value?
   2. Does it build trust?
   3. Is it appropriate to share?
   4. Is it relevant to the audience?
   5. Does it strengthen professional reputation?
5. **Decide.** `yes` only if the item clears all three axes. Never skip an axis.
6. **Write back** the status (`discarded` for "no"; leave `approved` for "yes"; never move an item to `drafted`, which belongs to the producer) and **report** the run summary, marking each "yes" as ready for a producer.

## Example

| Item | Verdict | Reason |
|---|---|---|
| Fixed a typo in the onboarding email | no | Routine fix, no story |
| Server-side bulk importer cuts import cost 100x | yes | Shipped capability with a real before-and-after metric; no matching published item |
| Bulk importer now handles CSV encoding edge cases | no | Same story as the item above two days apart; noted as a possible later sequel |

## The golden rule

People care far more about what they can learn, how they can improve or how they can solve a problem than about your schedule, meetings or routine tasks. Turn experiences into insights, not announcements.

## Pitfalls

- Hard-blocking anything that mentions a client. Redact or get approval; only genuinely sensitive categories are a "no".
- Flipping a `discarded` item back to `approved` without a person deciding.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
