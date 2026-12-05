---
name: offer-design
description: Turns a services capability into a concrete, scoped, priced offer a buyer can say yes to, chosen from a fixed set of offer shapes (assess, implement, migrate, optimize, manage, monitor, secure, recruit, train, limited access, share) by the buyer's stage. Use when someone says "we have the skills but nothing crisp to sell", "the offer isn't converting", "what should our entry offer be", "productize this service", or "design an offer ladder".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: gtm-strategy
---

# Offer Design

Most "marketing doesn't work" problems are offer problems. A services firm rarely sells
"capability"; it sells a shape: an audit, an implementation, a managed service. The same
skill sells as five different offers depending on where the buyer is. This skill picks the
shape by buying stage, scopes it to a fixed deliverable and price, and names the follow-on
before anything is sold. It sits upstream of every channel: fix the offer first, then
distribute it.

## When to use

- A campaign has a market and a capability but no crisp thing to sell.
- Outreach gets replies like "interesting, not now" or "what exactly do you do?".
- An offer isn't converting and you suspect the shape, not the message.
- You are entering a new segment and need an entry offer for it.

## Inputs

- The capability you can actually deliver, and who delivers it.
- The target segment and where most of it sits: cold, warm and evaluating, or existing client.
- Your delivery cost per day and any past deal history (win rates, typical deal sizes).

## Outputs

- One named offer per segment: shape, fixed deliverable, duration, price, who delivers.
- The ladder: entry offer, main offer, ongoing offer, with the trigger to move between them.
- A one-page offer sheet every channel and salesperson uses verbatim.

## The offer shapes

| Shape | Buyer stage it fits | Commitment asked |
|---|---|---|
| Assess / Audit | Cold, problem-aware | Low: days, fixed fee |
| Limited access (pilot, trial, sprint) | Cold to warm | Low: time-boxed |
| Share (workshop, teardown, thought leadership) | Cold | Very low: attention |
| Implement | Warm, already decided to act | High: project |
| Migrate | Warm, forced by a deadline or end-of-life | High: project |
| Optimize | Existing system, underperforming | Medium |
| Secure | Risk- or compliance-driven | Medium to high |
| Recruit | Capacity-constrained | Medium, per hire |
| Training | Team wants to own the capability | Low to medium |
| Manage / Monitor / Support | Existing client, post-project | Ongoing retainer |

## Steps

1. **Place the segment on the buying stage.** Look at your last 20 conversations in it.
   Done when you can say "most of this segment is cold / evaluating / already ours".
2. **Pick the shape by stage, not preference.** Cold buyer: Assess, Limited access or
   Share. Warm buyer: Implement or Migrate. Existing client: Optimize, Manage, Monitor.
   Done when one shape is chosen and the others are written down as not-now.
3. **Scope to a fixed deliverable.** Name the artefact the buyer holds at the end ("a
   prioritised findings report and a 90-day plan"), the duration, and what is out of scope.
   Done when two people on your team would deliver the same thing from the description.
4. **Price the entry offer to be a decision, not a negotiation.** Fixed price, no
   day-rate maths visible. If it needs procurement, it is not an entry offer. For a very low
   entry price see [tripwire-offers](../tripwire-offers/SKILL.md); for a free tier see
   [freemium](../freemium/SKILL.md). Done when the price fits on one line with no caveats.
5. **Design the ladder before you sell the entry.** An audit that leads nowhere is a cost
   centre. Write the follow-on offer and the moment you present it (usually at the
   read-out of the entry deliverable). Done when every entry offer names its next step.
6. **Write the one-page offer sheet.** Who it is for, the problem in the buyer's words,
   what they get, how long, the price, what happens next, one proof point. Mark any proof
   you do not yet have as `[needs confirmation]`. Done when sales and marketing use the
   same sheet.
7. **Test shapes in parallel, not in sequence.** If two shapes are plausible, run both
   through [pmf-variations](../pmf-variations/SKILL.md) for a fixed window.
8. **Record conversion by shape.** Done when your CRM can tell you, per shape, how many
   were proposed, won, and ascended.

## Measure it

| Key | Meaning | Input or derived |
|---|---|---|
| offers_proposed | Proposals sent for this offer shape | Input |
| offers_won | Proposals accepted | Input |
| win_rate | offers_won / offers_proposed | Derived |
| entry_completed | Entry engagements delivered | Input |
| ascended | Entry clients who bought the follow-on | Input |
| ascension_rate | ascended / entry_completed | Derived |
| days_to_decision | Median days from proposal to signature | Input |

## Benchmarks

Starting assumptions, to be replaced with your own data after 10 to 20 proposals:

- A fixed-price entry offer should close in under 2 weeks; longer means it is too big.
- A paid audit is the most common working entry offer for B2B services, with
  implementation as the follow-on.
- If fewer than 1 in 4 completed entry engagements ascend, the entry is mis-scoped or the
  follow-on is not being presented at the right moment.

## Pitfalls

- Selling "capability" or "hours" instead of a deliverable.
- An entry offer so thorough it answers the question the follow-on was meant to answer.
- Letting each channel rephrase the offer until it is five different offers.
- Discounting the main offer instead of designing a smaller entry shape.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
