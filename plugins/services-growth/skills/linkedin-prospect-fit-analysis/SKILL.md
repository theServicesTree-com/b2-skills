---
name: linkedin-prospect-fit-analysis
description: Compares a prospect's LinkedIn profile with yours across 10 metrics (services, industry, skills, education, experience, location, collaboration potential, audience, content, tech stack) and returns a scored compatibility table with an overall High/Medium/Low verdict, so you spend outreach time on the right people. Use when someone says "analyze this profile", "how compatible are we", "research this prospect", "check fit", "score this person", or uploads LinkedIn PDFs before outreach.
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-growth
---

# LinkedIn Prospect Fit Analysis

Cold outreach works when the opening line proves you looked, and when the person was worth messaging in the first place. This skill does both jobs. It pulls structured facts out of a prospect's LinkedIn profile, compares them with yours on ten specific metrics, and scores each one from real details, never "you both work in tech". The overall score tells you whether to spend the time; the findings become the raw material for the message.

## When to use

- Before writing a DM or InMail to a specific person.
- Triage of a batch of prospect profiles: who is worth a personal message, who is not.
- Partnership scouting: finding peers to co-deliver, refer or white-label with.

## Inputs

Ask for all three in one message, and wait for the full answer:

1. **Your profile.** Your LinkedIn PDF, or this table:

   | Field | Your answer |
   |---|---|
   | Name | |
   | Current title | |
   | Company | |
   | What you do / focus area | |
   | Tech stack or tools | |
   | Industries you serve | |
   | Regions / markets | |

2. **Prospect profile(s).** LinkedIn profile PDFs (Profile, More, Save to PDF) or pasted profile text.
3. **Your services.** The specific services you offer.

Never assume or fill in your own profile details.

## Outputs

One compatibility table per prospect, plus a ranked summary when three or more prospects are analyzed.

## Steps

1. **Collect prerequisites** (above). Done when you have your profile, at least one prospect profile and your services list.
2. **Extract prospect data.** From each profile, extract and mark anything absent as "Not listed":
   - Full name and current title
   - Current company or companies
   - Location (city, region, country)
   - Industries, current and past
   - Tech stack, tools, platforms
   - Services or consulting offerings described
   - Work history (companies, roles, tenure, regions)
   - Education (institution, country)
   - Skills, listed or clearly implied by experience
   - Audience and community signals (speaking, writing, groups, visible follower count)
   - Content and thought leadership (topics, tone, recent posts)
   - Business stage (solo, small team, agency, enterprise, investor-backed)
   If the PDF is image-only, say so and ask the user to confirm key fields manually. Done when every field has a value or "Not listed".
3. **Score the ten metrics.** For each, write a 1 to 2 sentence finding that cites specific details from both profiles, then score High, Medium or Low.
   1. **Common services** - overlap in what you both deliver.
   2. **Industry overlap** - same verticals, client types or sectors.
   3. **Common skills** - technical or strategic skills in both profiles.
   4. **Education country overlap** - studied in the same country; a shared professional formation.
   5. **Work experience overlap** - same employers, parent companies, regions or similar career arcs.
   6. **Same city or region** - current or past proximity.
   7. **Collaboration potential** - specific, realistic ways to work together: co-deliver, refer clients, white-label, partner on deals.
   8. **Audience and community overlap** - same professional communities, events or circles.
   9. **Content and thought-leadership alignment** - do your topics and narrative point the same way?
   10. **Tech stack affinity** - can your stacks work together or serve the same client environments? High if there is a natural hand-off or integration angle even when tools differ; Low only if fundamentally misaligned.
   Done when all ten rows have a specific finding.
4. **Overall score.** Apply the guide and write a 2 to 3 sentence rationale naming the strongest connection angles and the notable gaps.
   - **High** - 6 or more metrics High, and a genuine collaboration angle exists.
   - **Medium** - 3 to 5 metrics High; overlap is partial or indirect.
   - **Low** - fewer than 3 High; low return on outreach time.
5. **Batch handling.** Finish the full table for one prospect before starting the next. With three or more, end with a ranked summary (name, overall score, single best angle).
6. **Hand off.** Close with: "Analysis done. To write the outreach for <prospect>, use [linkedin-outreach-messages](../linkedin-outreach-messages/SKILL.md); it takes this table as input."

## Output format

```
## Compatibility analysis: <Prospect> x <You>

| Metric | Finding | Score |
|---|---|---|
| Common services | ... | High / Medium / Low |
| Industry overlap | ... | |
| Common skills | ... | |
| Education country overlap | ... | |
| Work experience overlap | ... | |
| Same city or region | ... | |
| Collaboration potential | ... | |
| Audience and community overlap | ... | |
| Content and thought leadership | ... | |
| Tech stack affinity | ... | |
| **Overall compatibility** | <2-3 sentence rationale> | **High / Medium / Low** |
```

## Quality checks

- Every finding names a concrete detail from the profiles (a company, a skill, a city, a post topic).
- Missing fields say "Not listed"; nothing is guessed.
- The overall score follows the counting rule, not gut feel.
- Profile data is used only for this outreach decision. Do not store or share it beyond what the user asked for.

## Pitfalls

- Scoring on job title alone. Read the experience and activity sections.
- Treating High compatibility as permission to pitch. It means a relevant conversation is likely, nothing more.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
