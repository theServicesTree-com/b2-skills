---
name: tools-and-widgets
description: Ships a small free web tool that automates one repetitive job the buyer does by hand, so it ranks, earns links, and produces a stream of self-qualified users you can follow up on based on usage. Use when someone says "build a free tool for lead gen", "a calculator or generator for our site", "engineering as marketing", "something better than a PDF lead magnet", or "a widget prospects would use every week".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: gtm-strategy
---

# Tools and Widgets

The canonical example is a free "blog idea generator" from a large marketing software
company. A tool is the strongest form of lead magnet: it is used repeatedly rather than
downloaded once, it is linkable so it compounds with search, and usage itself qualifies
the user. Firms that already build software or automation for clients are unusually well
placed: the marginal cost of a small tool is low, and several probably already exist as
unshipped internal scripts.

## When to use

- The buyer does a small repetitive task by hand and you can automate it in a page.
- Using the tool would self-select your ideal buyer.
- You have a few days of build capacity and someone to maintain it.

## Inputs

- One narrow job-to-be-done, ideally weekly.
- Build capacity measured in days, not months.
- A hosting surface with a real URL and analytics.

## Outputs

- A live tool on its own page, described in the buyer's words.
- A gated step (export, save, advanced option) that captures contact details.
- Usage instrumentation and a follow-up rule based on usage.

## Steps

1. **List candidate jobs.** Calculators (cost, ROI, sizing), generators (names, briefs,
   checklists), checkers (compliance, readiness, a profile or website audit), converters.
   Check your own internal scripts first. Done when you have five candidates.
2. **Pick by frequency.** A tool used weekly beats a cleverer one used once. Score each
   candidate on how often the buyer has the job and how clearly usage signals a buyer.
3. **Scope to one job.** A tool that does three things gets explained instead of used.
   Done when the page headline is one verb and one object ("Estimate your migration cost").
4. **No signup to get value.** The first use is free and immediate. Gate the export, the
   saved result, the PDF report or the advanced option.
5. **Build for search too.** A real page, a real URL, an explanation of the method,
   written in the buyer's words, so it accrues rankings and links.
6. **Instrument usage.** Track runs, inputs that signal a strong fit (company size, volume,
   an expensive result), and the gated action. Done when you can list users who hit the
   interesting cases.
7. **Follow up on usage, not on signup.** "You ran the estimator 14 times this month; want
   a second pair of eyes on the numbers?" is a warm opening. Draft follow-ups for the user
   to approve; never auto-send.
8. **Launch it like content** (see [lead-magnets](../lead-magnets/SKILL.md) for placement)
   and submit it to relevant directories and communities.
9. **Budget for maintenance.** A broken free tool is public evidence you ship things that
   rot. Done when an owner and a monthly check are named.

## Measure it

| Key | Meaning | Input or derived |
|---|---|---|
| visits | Tool page visits | Input |
| runs | Times the tool was used | Input |
| unique_users | Distinct users who ran it | Input |
| gated_actions | Users who completed the gated step | Input |
| qualified_users | Users whose inputs match your buyer profile | Input |
| meetings | Meetings from usage-based follow-up | Input |
| referring_domains | Sites linking to the tool | Input |
| runs_per_user | runs / unique_users | Derived |
| gate_rate | gated_actions / unique_users | Derived |

Downloads is the wrong metric for a tool. Runs per user tells you if it solves a recurring
job.

## Benchmarks

Starting assumptions: a gate rate of 5 to 15% of unique users is a reasonable early
range; runs per user below 1.5 after three months suggests the job is not recurring.

## Tools worth using

- Plain HTML and JavaScript, or Webflow, Softr or Bubble, for the page.
- Outgrow or Calconic for no-code calculators and quizzes.
- PostHog or Plausible for usage analytics.
- Google Search Console for rankings.

## Pitfalls

- Gating the first use.
- Building something clever that the buyer needs once a year.
- Collecting usage data without a follow-up rule.
- No owner, so it breaks quietly.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
