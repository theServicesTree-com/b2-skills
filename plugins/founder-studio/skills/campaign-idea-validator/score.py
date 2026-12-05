"""
campaign-idea-validator - scoring script.

The model never computes the score itself. It writes an evidence ledger (JSON)
and runs:

    python -X utf8 score.py <ledger.json>

This script:
  1. Validates the ledger (every signal present once, a valid status, a source
     and a quote behind every "found", the searches listed behind every
     "not_found", a reason behind every exclusion). Any problem = exit code 1
     and no score is printed.
  2. Computes two scores from the same evidence - signal weights and criterion
     weights - plus evidence coverage, band and verdict.
  3. Prints a Markdown block to paste into the report, then a JSON summary.

Statuses
  found        evidence opened in this run; score 0-5; COUNTS
  not_found    searched properly, nothing relevant exists; score 0; COUNTS
  cant_access  the source or tool could not be reached (paywall, login,
               JS-only page, no connector, paid tool); EXCLUDED
  not_checked  not attempted in this run (e.g. quick mode); EXCLUDED
  unverified   a claim failed the truth check and could not be re-sourced;
               EXCLUDED
"""
import json
import sys

# key: (criterion, signal weight)
SIGNALS = {
    "competitor-pricing-changes": ("ability_to_pay", 5),
    "annual-reports-of-market-makers": ("ability_to_pay", 4),
    "industry-growth-rate": ("ability_to_pay", 3),
    "big-tech-growth-segments": ("ability_to_pay", 2),
    "market-research-firms": ("ability_to_pay", 2),
    "stock-market-sector-growth": ("ability_to_pay", 2),
    "vc-pe-investment-into-sector": ("ability_to_pay", 2),
    "business-confidence-pmi": ("ability_to_pay", 1),
    "currency-fx-trend": ("ability_to_pay", 1),
    "gdp-growth": ("ability_to_pay", 1),
    "inflation-rate-trend": ("ability_to_pay", 1),
    "interest-rate-central-bank-policy": ("ability_to_pay", 1),
    "jobs-data": ("ability_to_pay", 1),
    "audience-ai-tools": ("audience_reachability", 5),
    "audience-hashtags": ("audience_reachability", 5),
    "audience-list-match-rate": ("audience_reachability", 5),
    "audience-podcasts": ("audience_reachability", 5),
    "audience-publications": ("audience_reachability", 5),
    "audience-social-accounts-followed": ("audience_reachability", 5),
    "audience-subreddits": ("audience_reachability", 5),
    "audience-websites-visited": ("audience_reachability", 5),
    "audience-youtube-channels": ("audience_reachability", 5),
    "campaign-audience-crm-match": ("audience_reachability", 5),
    "campaign-audience-data-completeness": ("audience_reachability", 5),
    "audience-bio-keywords": ("audience_specificity", 5),
    "audience-demographics-market": ("audience_specificity", 5),
    "campaign-audience-size": ("audience_specificity", 5),
    "competitor-content-seo-investment": ("competitor_landing_pages", 5),
    "competitor-g2-capterra-review-velocity": ("competitor_landing_pages", 5),
    "competitor-hiring-patterns": ("competitor_landing_pages", 5),
    "direct-competitor-count": ("competitor_landing_pages", 5),
    "product-hunt-launches-in-category": ("competitor_landing_pages", 4),
    "yc-portfolio-similarity": ("competitor_landing_pages", 3),
    "sector-leading-players": ("competitor_landing_pages", 2),
    "campaign-problem-names-failure": ("customer_pain", 5),
    "feedback-comments-no-sites-like-g2-and-clutch": ("customer_pain", 4),
    "reddit-community-growth-sentiment": ("customer_pain", 4),
    "competitor-outcome-claims": ("differentiation", 5),
    "white-space-analysis-unserved-niches": ("differentiation", 5),
    "campaign-target-market": ("icp_clarity", 5),
    "category-investor-funding": ("investor_validation", 3),
    "yc-rfs-match": ("investor_validation", 3),
    "big-tech-capex": ("investor_validation", 2),
    "china-five-year-plan": ("investor_validation", 2),
    "government-industrial-policy": ("investor_validation", 2),
    "sovereign-wealth-fund-flows": ("investor_validation", 2),
    "audience-conversation-topics": ("keyword_demand", 5),
    "campaign-similar-startups": ("keyword_demand", 5),
    "competitor-ad-longevity-meta": ("keyword_demand", 5),
    "news-sentiment-analysis-for-topic": ("keyword_demand", 5),
    "stack-overflow-tag-growth": ("keyword_demand", 5),
    "wikipedia-page-existence-edit-frequency": ("keyword_demand", 5),
    "github-repository-activity": ("keyword_demand", 4),
    "google-trends-trajectory": ("keyword_demand", 4),
    "hacker-news-developer-community-mentions": ("keyword_demand", 4),
    "jobs-by-tech": ("keyword_demand", 4),
    "jobs-to-people-ratio": ("keyword_demand", 4),
    "marketplace-listings-count": ("keyword_demand", 4),
    "podcast-coverage-of-topic": ("keyword_demand", 4),
    "sme-blogs": ("keyword_demand", 4),
    "tech-product-conferences": ("keyword_demand", 4),
    "academic-research-volume": ("keyword_demand", 2),
    "big5-consulting-research": ("keyword_demand", 2),
    "patent-filing-trends": ("keyword_demand", 2),
    "word-mention-in-earnings-calls": ("keyword_demand", 2),
    "campaign-outcome-one-result": ("message_problem_fit", 5),
    "campaign-outcome-time-frame": ("message_problem_fit", 5),
    "campaign-problem-statement": ("message_problem_fit", 5),
    "campaign-offer": ("offer_strength", 5),
    "campaign-offer-effort": ("offer_strength", 5),
    "big-tech-partner-incentives": ("offer_strength", 2),
    "regulatory-mandates": ("problem_urgency", 2),
    "political-election-cycle": ("problem_urgency", 1),
    "time-of-year-season": ("problem_urgency", 1),
    "campaign-audience-funding-headcount": ("trigger_event", 5),
    "job-postings-sector": ("trigger_event", 2),
    "sector-hiring-demand": ("trigger_event", 2),
    "sector-ma-activity": ("trigger_event", 2),
    "government-regulatory-policy-change": ("trigger_event", 1),
}

CRITERIA = [
    ("icp_clarity", "ICP Clarity"),
    ("customer_pain", "Customer Pain"),
    ("problem_urgency", "Problem Urgency"),
    ("trigger_event", "Trigger Event"),
    ("keyword_demand", "Keyword Demand"),
    ("ability_to_pay", "Ability to Pay"),
    ("audience_reachability", "Audience Reachability"),
    ("audience_specificity", "Audience Specificity"),
    ("investor_validation", "Investor Validation"),
    ("offer_strength", "Offer Strength"),
    ("message_problem_fit", "Message-Problem Fit"),
    ("conversion_potential", "Conversion Potential"),
    ("competitor_landing_pages", "Competitor Landing Pages"),
    ("differentiation", "Differentiation"),
]

# Criterion points out of 100. Conversion Potential has no campaign-level
# signal yet, so its points never count. Investor Validation carries 0.
CRITERION_POINTS = {
    "icp_clarity": 8, "customer_pain": 7, "problem_urgency": 5, "trigger_event": 5,
    "keyword_demand": 5, "ability_to_pay": 10, "audience_reachability": 12,
    "audience_specificity": 8, "offer_strength": 10, "message_problem_fit": 8,
    "conversion_potential": 7, "competitor_landing_pages": 8, "differentiation": 7,
    "investor_validation": 0,
}

COUNTED = {"found", "not_found"}
EXCLUDED = {"cant_access", "not_checked", "unverified"}
EVIDENCE_FLOOR = 0.60  # share of signal weight that must be checked


def band(v):
    if v is None:
        return "Not enough to check"
    if v >= 75:
        return "Hot"
    if v >= 60:
        return "Promising"
    if v >= 45:
        return "Mixed"
    return "Weak"


VERDICT = {
    "Hot": "Pursue: test it now.",
    "Promising": "Pursue after fixes: refine the weak spots, then test.",
    "Mixed": "Rework before spending: fix the weakest criteria and re-validate.",
    "Weak": "Don't pursue as it stands: rework the idea or switch to an alternative.",
}


def validate(rows):
    errors = []
    seen = {}
    for i, r in enumerate(rows):
        k = r.get("key")
        if k not in SIGNALS:
            errors.append(f"row {i}: unknown signal key {k!r}")
            continue
        if k in seen:
            errors.append(f"{k}: appears twice")
        seen[k] = r
        st = r.get("status")
        if st not in COUNTED | EXCLUDED:
            errors.append(f"{k}: invalid status {st!r}")
            continue
        sc = r.get("score")
        if st == "found":
            if not isinstance(sc, int) or isinstance(sc, bool) or not 0 <= sc <= 5:
                errors.append(f"{k}: 'found' needs an integer score 0-5, got {sc!r}")
            if not str(r.get("source", "")).strip():
                errors.append(f"{k}: 'found' with no source")
            if not str(r.get("evidence", "")).strip():
                errors.append(f"{k}: 'found' with no evidence quote")
        elif st == "not_found":
            if sc not in (0, None):
                errors.append(f"{k}: 'not_found' must score 0, got {sc!r}")
            if not r.get("searched"):
                errors.append(f"{k}: 'not_found' must list what was searched")
        else:
            if sc is not None:
                errors.append(f"{k}: excluded status '{st}' must have score null")
            if not str(r.get("reason", "")).strip():
                errors.append(f"{k}: '{st}' needs a reason")
    for k in SIGNALS:
        if k not in seen:
            errors.append(f"{k}: missing from the ledger")
    return errors, seen


def compute(seen):
    sw = {c: 0 for c, _ in CRITERIA}
    for k, (c, w) in SIGNALS.items():
        sw[c] += w

    def eff_signal(k):
        return SIGNALS[k][1]

    def eff_criterion(k):
        c, w = SIGNALS[k]
        return CRITERION_POINTS[c] * w / sw[c] if sw[c] else 0.0

    def score_with(eff):
        n = d = 0.0
        per = {c: [0.0, 0.0] for c, _ in CRITERIA}
        for k, r in seen.items():
            if r["status"] in COUNTED:
                s = r["score"] or 0
                e = eff(k)
                n += s * e
                d += 5 * e
                per[SIGNALS[k][0]][0] += s * e
                per[SIGNALS[k][0]][1] += 5 * e
        return (100 * n / d if d else None), per

    sig, per_sig = score_with(eff_signal)
    crit, _ = score_with(eff_criterion)

    total_w = sum(w for _, w in SIGNALS.values())
    checked_w = sum(SIGNALS[k][1] for k, r in seen.items() if r["status"] in COUNTED)
    coverage = checked_w / total_w

    counts = {s: 0 for s in sorted(COUNTED | EXCLUDED)}
    for r in seen.values():
        counts[r["status"]] += 1

    crit_rows = []
    for c, label in CRITERIA:
        keys = [k for k, (cc, _) in SIGNALS.items() if cc == c]
        num, den = per_sig[c]
        crit_rows.append({
            "criterion": label,
            "signals": len(keys),
            "signal_weight_share": round(100 * sw[c] / total_w, 1),
            "criterion_points": CRITERION_POINTS[c],
            "found": sum(1 for k in keys if seen[k]["status"] == "found"),
            "not_found": sum(1 for k in keys if seen[k]["status"] == "not_found"),
            "excluded": sum(1 for k in keys if seen[k]["status"] in EXCLUDED),
            "score_pct": round(100 * num / den) if den else None,
        })

    b_sig, b_crit = band(sig), band(crit)
    if coverage < EVIDENCE_FLOOR:
        verdict = (f"Not enough evidence yet: only {coverage:.0%} of the signal weight could be "
                   f"checked (minimum {EVIDENCE_FLOOR:.0%}). Don't decide on this score; "
                   f"get the missing evidence first.")
    elif sig is None:
        verdict = "No score: nothing could be checked."
    else:
        verdict = VERDICT[b_sig]
        if crit is not None and b_crit != b_sig:
            verdict += f" Note: the criterion-weighted score puts this idea in a different band ({b_crit})."
    return {
        "signal_weight_score": None if sig is None else round(sig, 1),
        "signal_weight_band": b_sig,
        "criterion_weight_score": None if crit is None else round(crit, 1),
        "criterion_weight_band": b_crit,
        "coverage_pct": round(100 * coverage, 1),
        "evidence_floor_pct": int(100 * EVIDENCE_FLOOR),
        "verdict": verdict,
        "counts": counts,
        "signals_total": len(SIGNALS),
        "criteria": crit_rows,
    }


def markdown(res):
    f = lambda v: "-" if v is None else f"{v:.0f}"
    lines = [
        "| | Score | Band |",
        "|---|---|---|",
        f"| **Signal weights** | **{f(res['signal_weight_score'])}/100** | {res['signal_weight_band']} |",
        f"| Criterion weights | {f(res['criterion_weight_score'])}/100 | {res['criterion_weight_band']} |",
        "",
        f"**Evidence coverage:** {res['coverage_pct']:.0f}% of the signal weight was checked "
        f"(minimum {res['evidence_floor_pct']}% to give a verdict).",
        "",
        f"**Verdict:** {res['verdict']}",
        "",
        "**Signals ({}):** {} found / {} searched, not found (scored 0) / {} can't access / "
        "{} not checked / {} failed the truth check".format(
            res["signals_total"], res["counts"]["found"], res["counts"]["not_found"],
            res["counts"]["cant_access"], res["counts"]["not_checked"], res["counts"]["unverified"]),
        "",
        "| Criterion | Signals | Signal weight | Criterion pts | Found | Not found | Excluded | Score |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for c in res["criteria"]:
        sc = "-" if c["score_pct"] is None else f"{c['score_pct']}%"
        lines.append(f"| {c['criterion']} | {c['signals']} | {c['signal_weight_share']}% | "
                     f"{c['criterion_points']} | {c['found']} | {c['not_found']} | {c['excluded']} | {sc} |")
    return "\n".join(lines)


def main():
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print("usage: python -X utf8 score.py <ledger.json>")
        sys.exit(2)
    with open(sys.argv[1], encoding="utf-8") as fh:
        data = json.load(fh)
    rows = data["signals"] if isinstance(data, dict) else data
    errors, seen = validate(rows)
    if errors:
        print("LEDGER REJECTED: fix these and run again. No score was produced.")
        for e in errors:
            print(" -", e)
        sys.exit(1)
    res = compute(seen)
    print(markdown(res))
    print("\n---JSON---")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
