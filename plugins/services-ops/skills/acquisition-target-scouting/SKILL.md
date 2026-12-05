---
name: acquisition-target-scouting
description: Qualifies a founder-led services business as a partnership or acquisition target at the top of the funnel. Captures a profile, applies hard disqualifiers, runs a structured founder interview, notes character signals, and returns Pass, Conditional or Disqualify with a recommended track (build-stage incubation or post-revenue acceleration) and a logged next action. Use when someone says "scout this company", "qualify this founder", "add a prospect", "is this a fit for us" or "run target scouting".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-ops
---

# Acquisition Target Scouting

The top of a buy-and-build funnel should say no far more often than yes. Disqualifying a weak
target at scout stage costs one conversation. Finding out after diligence costs months. This
skill runs a short, consistent qualification: a profile, hard stops, a founder interview aimed
at the weak spots, and a read on the founder's character. It ends with a verdict and a track:
build-stage targets go to an incubation track, revenue-generating businesses to an
acceleration or acquisition track.

## When to use

- A founder or business has come in by referral, event, LinkedIn or inbound enquiry.
- You are working through a list of possible targets and need a consistent first filter.
- A stalled prospect needs a fresh go or no-go.

## Inputs

| Input | Required | Notes |
|---|---|---|
| Company and founder name | Yes | |
| Sector | No | |
| Country and city | No | |
| Source | No | Referral, LinkedIn, event, inbound. |
| Revenue status | No | Pre-revenue or post-revenue; decides the track. |
| First-interaction notes | No | Anything from the intro call, email or referrer. |
| Your firm's screening criteria | No | Your own disqualifiers and thesis. If absent, use the defaults below and mark them `[needs confirmation]`. |

## Outputs

- Verdict: **Pass**, **Conditional** or **Disqualify**, with the reasons.
- Track (if Pass): **Incubation** (pre-revenue) or **Acceleration** (post-revenue).
- A one-paragraph qualification summary.
- A pipeline record in your CRM at stage "Scout", or "Archived" with the reason if disqualified.
- A logged next action with an owner and a date.

## Steps

1. **Capture the profile.** Company, founder, sector, geography, source, revenue status and
   first-interaction notes. Check your CRM first. If the target already exists, update that
   record instead of creating a duplicate. Done when the profile is complete or the gaps are listed.
2. **Apply the hard disqualifiers.** Any one of these ends the process. Starting set; replace
   with your own thesis:
   - Outside your sector or geography focus, with no credible fit.
   - The founder will not commit full time, or will not put their own money or time at risk.
   - Unresolved legal, regulatory or reputational problems.
   - Business model depends on one client or one contract you cannot see past.
   - The founder will not share basic information (customers, revenue, ownership).

   Also note green flags: repeat customers, referral-led growth, a founder with deep domain
   expertise, a team that already runs without the founder for days at a time. Done when you
   have a clear "no hard stop" or a named disqualifier.
3. **Interview the founder.** You do not need every question. Probe the weak areas. Priority areas:

   | Area | What to find out |
   |---|---|
   | Idea | The problem solved, why it is different, the founder's long-term vision. |
   | Founder background | Earlier ventures, own money or time at risk, management style, commitment to the target market. |
   | Expertise and team | Domain depth; who else is on the team, and how dependent the business is on the founder. |
   | Market and sales | Ideal customer, how they reach customers, why now. |
   | Traction | Feedback gathered, paying customers, revenue to date, repeat business. |
   | Their ask | Which support they need most (finance, HR, marketing, sales, admin, governance). |

   If time allows or an area looks weak, also cover: operations and delivery, finances and unit
   economics, legal and ownership structure, goals and exit expectations. Done when every
   priority area has at least one evidence-based note.
4. **Note character signals.** Observe; do not run a formal psychometric test at this stage.
   The traits that matter most, and should be treated as non-negotiable: **trustworthiness,
   reliability, and responsibility with other people's money.** Note concrete examples (kept or
   missed commitments, how they talk about past partners and investors, openness about
   failures). A clear red flag on any non-negotiable trait leads to Disqualify. If your firm
   uses a formal psychometric assessment, schedule it for after the scout stage. Done when
   signals are recorded with examples.
5. **Write the qualification summary.** One paragraph: what they do and for whom; why they fit
   or don't fit your model; the main risks or red flags; the track recommended (Incubation,
   Acceleration or Decline). Done when someone who missed the call could act on it.
6. **Record it in your CRM.** Set the stage to "Scout", or "Archived" with the reason. Store the
   summary in the description. Note the record ID for later stages. Done when the record exists
   and is not a duplicate.
7. **Log the next action.**

   | Verdict | Next action |
   |---|---|
   | Pass, Incubation | Send the application forms for the incubation track; schedule an intro call. |
   | Pass, Acceleration | Send the application forms for the acceleration track; schedule an intro call; ask for the last two years of financial statements. If revenue is established, start acquisition due diligence. |
   | Conditional | List exactly what is missing; set a follow-up date. |
   | Disqualify | Archive with the reason; send a courteous decline. |

   Done when the action has an owner and a date. Ask before sending any email to the founder.

## Output format

```
Target: <company> (<founder>)   Source: <source>   Date: <date>
Verdict: Pass / Conditional / Disqualify
Track: Incubation / Acceleration / n/a

Summary: <one paragraph>
Hard-stop check: <clear / named disqualifier>
Green flags: <list>
Character signals: <trait: example>
Next action: <action>, owner <name>, due <date>
```

## Measure it

| Key | Meaning | Input or derived |
|---|---|---|
| `targets_scouted` | Targets taken through this skill | Input |
| `passed` | Verdict Pass | Input |
| `conditional` | Verdict Conditional | Input |
| `disqualified` | Verdict Disqualify | Input |
| `pass_rate` | `passed / targets_scouted` | Derived |

## Pitfalls

- **Falling for the pitch.** Founders are good at selling. Score evidence (customers, revenue,
  kept commitments), not enthusiasm.
- **Skipping the character read because the numbers look good.** A great business run by
  someone careless with other people's money is a bad deal.
- **A high pass rate.** If most targets pass, the filter is too loose. Most should be stopped here.
- **Duplicate records.** Always search before creating.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
