---
name: startup-outcomes-dataset
description: Builds a dataset of historical startups and how far each actually got — one row per company with the outcome it sold, how it beat the incumbent, its published stage (public, acquired, dead, active-growth, active-early) and its founders — from free public sources such as the YC directory, accelerator portfolios, Show HN and VC portfolio pages, kept separate from forward-looking "big ideas" lists. Use when someone asks to "pull YC startups with outcomes", "build startup success training data", or "compare an idea with what actually worked".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: founder-studio
---

# Startup Outcomes Dataset

Services of the future sell outcomes, so it pays to study the outcomes of the past. This skill builds a table where each row is one historical startup with four things: (a) the outcome it sold, (b) whether it beat the incumbent on cheaper, better or faster, or created a new category, (c) how far it actually got, and (d) who the founders were. That is the shape you need to compare a new idea against what worked, or to train a model that predicts whether an idea will work.

The rule that makes it useful: **facts are copied, never guessed.** A hallucinated funding round or founder bio poisons the exact dataset this exists to build.

## When to use

- Before scoring a new idea, to find historical companies that sold the same outcome and see how they ended.
- To build or refresh training data for an idea-scoring model.
- To set "what the smart money predicts" (big-ideas lists) against "what actually happened" (outcomes).

## Inputs

- Which sources to pull, and for YC how many years back (seven is a good default).
- Somewhere to save JSON files, one per source.
- Web access. Some VC and publisher sites refuse requests from cloud or datacenter IP addresses; run those pulls from an ordinary workstation connection.

## Outputs

One file per source, `ideas-<source>-latest.json`, in this format:

```json
{
  "source": "yc",
  "source_label": "Y Combinator",
  "batch_slug": "<pull date or batch>",
  "companies": [
    {
      "slug": "<the source's own id for the company>",
      "name": "<company>",
      "one_liner": "<what it does, as published>",
      "industries": ["<as published>"],
      "url": "<company or profile URL>",
      "batch": "<batch or cohort, if published>",
      "stage": "<published status, or omitted>",
      "founder_bio": "<published bio, or omitted>"
    }
  ]
}
```

Plus a status table per run: rows per source, and how many rows have a stage and a founder bio.

## Field rules

| Field | Where it comes from | Rule |
|---|---|---|
| `stage` | Copied from the source | The training label. Use `Public`, `Acquired`, `Dead`, `Active — Growth stage`, `Active — Early stage`. Split Active into Early and Growth on purpose: still Active at growth stage five years in is a very different outcome from still Early. If the source publishes no status, leave it empty. Empty means **unknown**, never "Active". |
| `founder_bio` | Copied from the source | Only what the source published. Never write one from memory or inference. |
| `outcome` | Classified from the one-liner, after import | The result the customer buys (e.g. "invoices paid faster"). It is a reading of the text, so classification is acceptable. |
| `improvement` | Classified from the one-liner, after import | One of: Cheaper, Better, Faster, New category. Also a reading, so classification is acceptable. |

## Sources

| Source | How to get it | Stage? |
|---|---|---|
| Y Combinator | The community `yc-oss` project publishes a free daily JSON mirror of the YC directory (`https://yc-oss.github.io/api/companies/all.json`). Filter by batch year. Map YC's status: Public, Acquired, Inactive → Dead, Active → Early or Growth using the directory's stage field. | Yes |
| Techstars and other accelerators | The public portfolio pages. Techstars' site search is backed by a public, search-only index whose config the site itself serves; read it fresh each run rather than hard-coding a key. | Usually no — leave empty |
| Show HN | The Hacker News search API, filtered to Show HN posts. Useful for recent launches. | No |
| VC portfolios | Many VC sites run on WordPress, where `/wp-json/wp/v2/<post-type>` returns the portfolio as JSON; try that first. Otherwise open the portfolio page and list every company with its own one-line description. | Rarely; copy only if shown |
| Founder bios | Each company's own directory profile (e.g. its YC company page). Pull in small, resumable batches. | — |
| "Big ideas" lists (e.g. a16z's annual Big Ideas in Tech) | The publisher's pages, one row per idea. | **Never an outcome** — see step 5 |

Paid databases such as Crunchbase are deliberately left out; add one only if you hold a licence that allows this use.

## Steps

1. **Pull the free sources.** YC first (it carries stage), then accelerator portfolios and Show HN. Treat each source as independent, so one failing doesn't cost you the others. Done when each source has a file or a clear "unreachable" line in the status table.

2. **Pull VC portfolios.** Try the WordPress JSON route, then the page itself. For a page with no machine-readable list, open it and transcribe every company with its own one-liner. Don't add companies you didn't see on the page. Done when each firm has a file or a "no portfolio retrieved" line.

3. **Enrich founder bios** in batches of around 200, resuming where the last batch stopped. Write only bios the source published. Done when the batch finishes or the source runs out.

4. **Deduplicate per source.** The key is (source, the source's own slug), so a refresh updates rows instead of duplicating them, and two sources that reuse a slug stay distinct. A large pull can be split across `ideas-<source>-partN-latest.json` files; the `source` field inside the file decides which source they belong to. Never touch hand-entered rows that have no source id. Done when re-running a pull changes no row counts unless the source changed.

5. **Keep predictions out of the labels.** Load big-ideas lists under their own source (e.g. `a16z-bigideas`) with stage `Thesis - unproven (<publisher> Big Idea <year>)`, so they can't be mistaken for companies whose result is merely unknown. When building a training set, filter them out (`stage NOT LIKE 'Thesis%'`). Their value is the comparison: what the best-funded investors expect next, set against what the historical rows say worked.

6. **Classify outcome and improvement** for each row from its one-liner, in batches. Flag one-liners too vague to classify instead of guessing. Done when every row has both fields or a "too vague" flag.

7. **Report status.** Rows per source, the share with a stage, the share with a founder bio, the stage breakdown (e.g. "4,456 YC companies: 335 acquired or public, 497 dead"), and any sources that failed. Done when the table is produced.

## Using the dataset

- **Find comparables for a new idea.** Match on outcome and improvement, not industry keywords. Report how comparables ended: how many reached Growth, Acquired or Public, and how many died.
- **Base rates.** Death rate by outcome type, by improvement type, by batch year. Small groups (under about 20 companies) are anecdotes; say so.
- **Train only on known labels.** Exclude empty stage and anything labelled Thesis. Recent batches are mostly Active — Early because they haven't had time; consider a minimum age before counting a row as a label.

## Quality checks

- No `stage` or `founder_bio` value exists that the source didn't publish.
- Empty stage is empty, not defaulted.
- Big-ideas rows are labelled Thesis and excluded from training filters.
- Re-running a pull doesn't duplicate rows.

## Pitfalls

- **Survivorship in the source.** Directories under-report failures; a company that quietly stopped may still show Active. Treat Active rows older than about five years with care.
- **Datacenter blocks.** A 403 from a VC site isn't a missing portfolio. Retry from a workstation before recording it as unavailable.
- **One-liners drift.** Companies rewrite them after pivots. The one-liner describes what they sell now, not what they started with.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
