---
name: yc-fit-check
description: Scores a startup or services idea against Y Combinator's current Requests for Startups (forward-looking — where YC wants to fund) and against similar YC portfolio companies (backward-looking — what YC already funded), and returns two signals with confidence and sources. Use when someone asks "does YC fund this?", "is there a YC company doing X?", "how does this match YC's RFS?", or a validation run needs the yc-rfs-match and yc-portfolio-similarity signals.
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: founder-studio
---

# YC Fit Check

A quick read on whether smart money is signalling that a space is investable. It produces two signals. The **RFS match** is forward-looking: YC's published list of spaces it wants to fund this season. **Portfolio similarity** is backward-looking: what YC has already funded nearby. A strong reading on either is positive validation; strong on both is the clearest "YC sees this opportunity" signal. Strong portfolio similarity alone can mean the slot is already taken — which is why the skill separates direct competitors from adjacent players.

## When to use

- Early idea validation, alongside [campaign-idea-validator](../campaign-idea-validator/SKILL.md) (which uses both signals) or [pmf-desk-validation](../pmf-desk-validation/SKILL.md).
- Before pitching investors, to know which RFS theme to cite and which YC companies they'll compare you to.
- When an advisor wants to know if a services idea sits inside a current investment thesis (for example, AI-native service companies).

## Inputs

A short description of the idea. These three fields are enough:

```json
{
  "TOPIC": "<the idea in a few words>",
  "INDUSTRY": "<the buyer's industry>",
  "YOUR_PRODUCT": "<what you sell, one line>"
}
```

Web search or fetch is needed to read the live RFS page and search the YC directory.

## Outputs

```json
{
  "target": {"topic": "<topic>"},
  "signals": {
    "yc-rfs-match": {
      "value": "<1–2 sentence summary: which RFS item, how close, why>",
      "confidence": "high | medium | low | none",
      "raw": {"best_match": "<RFS title>", "score": 1-5,
              "secondary_matches": ["<RFS title>"], "source": "<RFS URL>"}
    },
    "yc-portfolio-similarity": {
      "value": "<1–2 sentence summary: how many YC companies, direct or adjacent, and whether the slot is open>",
      "confidence": "high | medium | low | none",
      "raw": {"top_matches": [{"name": "<company>", "batch": "<batch>",
                               "relation": "direct | adjacent | unrelated",
                               "source": "<company page URL>"}]}
    }
  },
  "metadata": {"rfs_edition": "<season and year shown on the page>",
               "rfs_fetched_at": "<ISO date>", "fetched_at": "<ISO date>"}
}
```

Every company name, batch and RFS title must come from a page opened in this run.

## Steps

1. **Load the current RFS list.** Open `https://www.ycombinator.com/rfs` and record each item's title and description, plus the season the page shows. If you have a saved copy, use it only if it is under about 90 days old and from the current season; otherwise refresh. Done when you have the current list with its edition and fetch date.

2. **Score the idea against the RFS list.** Compare the idea to every item and return:
   - `best_match` — the closest item, or none;
   - `score` — 1–5 (5 = direct fit, 1 = no real overlap);
   - up to two `secondary_matches`;
   - two or three sentences of reasoning.

   Then write the signal `value` as a 1–2 sentence summary.

3. **Find similar YC portfolio companies.** Search the directory at `https://www.ycombinator.com/companies` (or `site:ycombinator.com/companies "<keyword>"`) for 2–3 keywords from the topic. A free, daily JSON mirror of the directory is also published by the community `yc-oss` project (`https://yc-oss.github.io/api/companies/all.json`) — useful for keyword matching without scraping. Take the top five by relevance, deduplicate, and **read each company's current description**. Classify each as a direct competitor, an adjacent player, or keyword-matched but unrelated.

4. **Compose the two signals** with confidence levels:
   - **high** — a direct semantic match to an RFS title or description, or several clearly direct YC competitors;
   - **medium** — partial or adjacent (e.g. the RFS is about AI service companies and the idea enables service companies);
   - **low** — weak keyword overlap only;
   - **none** — no signal; the idea is outside YC's current thesis.

5. **Save the result** with the date, so a re-run on the same idea within a couple of months doesn't repeat the work. Done when the JSON above is complete and every name has a source.

## Quality checks

- The RFS edition and fetch date are recorded.
- Every YC company listed was opened and classified from its current description, not its name.
- "Direct" versus "adjacent" is explicit for each company.

## Pitfalls

- **The RFS is seasonal.** It changes roughly twice a year. A stale list scores against last year's thesis.
- **Portfolio similarity is not competition.** Many YC companies pivot. Read what they do now.
- **A high similarity score isn't all good.** Five YC companies doing exactly this may mean the slot is gone. Report the count of direct competitors separately from adjacent ones.
- **Memory is not a source.** Don't name YC companies or batches you haven't seen on a page in this run.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
