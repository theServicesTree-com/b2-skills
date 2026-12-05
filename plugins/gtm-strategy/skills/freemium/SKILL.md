---
name: freemium
description: Decides whether a product genuinely qualifies for a permanent free tier, then picks the limit that correlates with value, instruments activation and limit-hits, and converts users at the constraint rather than on a calendar. Use when someone says "should we offer a free plan", "design our freemium tier", "free to paid conversion is low", "product-led growth", or "what should the free limit be". Not for pure services; use a tripwire instead.
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: gtm-strategy
---

# Freemium

Pay a little to give a lot away. A free tier is a real cost, paid in support and
infrastructure, in exchange for distribution and product-led conversion. It works only
when the marginal cost of a free user is near zero, which is why it suits software and
productised tools and does not translate to services, where the free tier is a person's
time. Different from a time-boxed trial (a "limited access" shape in
[offer-design](../offer-design/SKILL.md)) and from a cheap paid entry
([tripwire-offers](../tripwire-offers/SKILL.md)).

## When to use

- You have a product, or a productised tool inside a services firm, that delivers value
  without your team's time.
- Users would naturally hit a usage or capability limit as they get more value.
- You can support free users cheaply (self-serve help, community, docs).

If free users would cost delivery hours, stop here and use a tripwire or a trial.

## Inputs

- The product and its cost per active user per month.
- Candidate limits: seats, volume, history, projects, integrations, exports.
- Product analytics and a way to prompt users in the product.

## Outputs

- A go or no-go on freemium, with the cost-per-free-user figure behind it.
- The chosen constraint and where it bites.
- Defined activation and limit-hit events, instrumented.
- In-context upgrade prompts at the constraint.

## Steps

1. **Pass the cost gate.** Calculate cost per free user per month, including support.
   Multiply by the free users you expect for a year. Done when someone who owns the budget
   has agreed that number is acceptable as marketing spend.
2. **Pick the constraint that tracks value.** The limit should bind after the user has
   seen value, not before. Seats suit collaboration tools; volume suits usage tools;
   history suits record-keeping. A wrong limit either blocks users before value or never
   binds. Done when you can say "a user who gets real value hits this within N weeks".
3. **Make the free tier genuinely useful.** A crippled tier creates churn and bad word of
   mouth, which is negative distribution.
4. **Instrument two moments:** activation (value landed) and limit-hit (constraint bites).
   Everything downstream depends on knowing both. Done when both events appear in
   analytics with user IDs.
5. **Convert at the constraint, not on a calendar.** Prompt in context when they hit the
   limit, with the specific thing the upgrade unlocks. Drafts of any upgrade emails go to
   the user for approval before sending.
6. **Let free users distribute.** Sharing, collaboration invites and public artefacts with
   your name on them turn the tier into a channel. Without this, it is just a cost.
7. **Watch support load weekly.** The failure mode is a free tier that consumes the team.
   Set a threshold that triggers a review of the limit.

## Measure it

| Key | Meaning | Input or derived |
|---|---|---|
| free_signups | New free accounts | Input |
| activated | Free accounts reaching the activation event | Input |
| limit_hits | Accounts hitting the constraint | Input |
| paid_conversions | Free accounts that upgraded | Input |
| support_hours_free | Support hours spent on free users | Input |
| activation_rate | activated / free_signups | Derived |
| limit_hit_rate | limit_hits / activated | Derived |
| free_to_paid | paid_conversions / free_signups | Derived |
| conversion_at_limit | paid_conversions / limit_hits | Derived |

## Benchmarks

Starting assumption: free-to-paid of 1 to 5% is a common sanity range across software;
replace it with your own numbers, and do not treat it as a target. If limit_hit_rate is
very low, the limit is too generous; if activation is low, the limit or onboarding blocks
value.

## Tools worth using

- PostHog, Amplitude or Mixpanel for activation and limit-hit events.
- Stripe Billing or Paddle for upgrades.
- Intercom, Crisp or a community forum for low-cost free-tier support.

## Pitfalls

- Offering a free tier on a service, where it is unpaid consulting.
- Measuring signups instead of activation.
- Upgrade prompts on a timer instead of at the constraint.
- No sharing mechanic, so the free base never grows the paid base.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
