---
name: pmf-variations
description: Runs cheap, parallel variants of segment, offer shape, price and message through the same low-cost channel to find which combination produces real buyer pull, and kills the losers in writing. Use when someone says "the offer isn't pulling and we don't know why", "is it the market or the message", "test a few positionings", "find product-market fit", or "which segment should we go after first".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: gtm-strategy
---

# PMF Variations

A structured search over the fit space instead of one bet iterated forever. When an offer
isn't pulling, the problem could be the market, the offer, the price or the message, and
changing all four at once teaches you nothing. This skill changes one axis at a time, keeps
each variant small enough that killing it costs nothing, and defines "pull" before the test
starts so the result can't be argued away afterwards.

## When to use

- An offer gets polite interest but no booked calls.
- You have 2 to 4 plausible segments or framings and no evidence which is right.
- The team keeps debating positioning without data.

Retire this skill once one combination clearly wins; then run that as a normal campaign.

## Inputs

- One product or service.
- 2 to 4 candidate segments, and 2 to 4 candidate offer framings or price points.
- One cheap channel you can run identically for every variant (usually LinkedIn plus
  email to named prospects).
- A cost cap per variant (hours and money).

## Outputs

- A variant grid: what was tested, what changed, what stayed fixed.
- Per-variant counts and a ranked read of which combination produced pull.
- A written kill list with the reason each loser failed.
- One winner promoted to a real campaign.

## Steps

1. **Name the axes.** Segment, offer shape (audit, pilot, productised package, retainer; see
   [offer-design](../offer-design/SKILL.md)), price point, message. Done when every variant
   differs from the control on exactly one axis.
2. **Define pull in advance.** Replies and likes are not pull. A booked call with a
   qualified buyer is. Write the threshold: for example, 2 to 3 qualified calls from 50
   well-targeted sends. Done when the threshold is written before the first send.
3. **Cap the cost per variant.** A variant that needs a month of build is not a variant,
   it is a pivot. Done when each variant can launch within a week.
4. **Build each variant's list.** 50 to 100 named prospects per segment variant, matched on
   seniority and company size so the list isn't the hidden variable.
5. **Run every variant through the same channel and cadence.** Same number of touches, same
   timing, no paid spend. Any step that sends messages runs as a draft for the user to
   approve before sending.
6. **Log counts per variant**, not impressions. See the table below.
7. **Read the result at the window's end, not before.** Two weeks is a reasonable minimum
   for B2B outreach to resolve.
8. **Kill losers out loud.** Write what was killed and why ("segment B: 0 calls from 60
   sends; replies said budget sits with procurement"). Otherwise the same variant returns
   next quarter.
9. **Promote the winner** to a real campaign with its own channel plan. Done when the
   winning segment, offer, price and message are written on one page.

## Measure it

| Key | Meaning | Input or derived |
|---|---|---|
| sends | Prospects contacted in the variant | Input |
| replies | Any reply | Input |
| positive_replies | Replies expressing interest | Input |
| qualified_calls | Booked calls with a qualified buyer | Input |
| proposals | Proposals sent | Input |
| reply_rate | replies / sends | Derived |
| pull_rate | qualified_calls / sends | Derived |

## Benchmarks

Starting assumptions, not targets:

- 2 to 3 qualified conversations per variant from about 50 sends is a signal.
- Zero replies across about 50 well-targeted sends points at the offer, not the channel.
- If every variant scores the same, the message is probably too generic to discriminate.

## Tools worth using

- Apollo, LinkedIn Sales Navigator or Clay for building matched lists.
- Instantly, Lemlist or your CRM's sequencer for identical cadences.
- Carrd or a single landing page per variant if the test needs a page.

## Pitfalls

- Changing two axes at once and then arguing about which one worked.
- Declaring a winner on replies instead of qualified calls.
- Letting the best salesperson run the favourite variant.
- No written kill list, so dead ideas come back.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
