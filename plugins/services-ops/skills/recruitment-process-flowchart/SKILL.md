---
name: recruitment-process-flowchart
description: Maps a recruitment process as a clean vertical flowchart (SVG plus a standalone, printable HTML file) and supplies a proven eight-step default process, from opening a ticket to submitting a shortlist, with two outputs, a screened-candidate report and a turnaround-time report. Use when someone says "recruitment flow chart", "hiring workflow diagram", "map our hiring process", "candidate sourcing process visual" or pastes a list of hiring steps and asks for a chart.
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-ops
---

# Recruitment Process Flowchart

A hiring process that is only in recruiters' heads is run differently by each of them. This
skill does two things. It gives you a tight, eight-step default process for agency-style or
in-house recruitment, and it draws whatever process you have as a one-page flowchart that people
can print, share and argue about. The diagram rules are fixed (one accent colour, numbered steps,
dashed output cards), so every process map you make looks the same.

## When to use

- Documenting or standardising how your team recruits.
- Onboarding a new recruiter or a client to your process.
- Pasting a list of steps and wanting a visual.

## Inputs

| Input | Required | Notes |
|---|---|---|
| Process steps | No | A numbered or bulleted list. If none is given, offer the default process below. |
| Outputs or deliverables | No | Drawn as terminal cards. |
| Accent colour | No | One brand hex colour. Defaults to a warm orange. |
| Orientation | No | Vertical by default; horizontal on request. |
| Format | No | Inline SVG and standalone HTML by default; also a document or slide on request. |

## Default process

| Step | Title | Details |
|---|---|---|
| 1 | Ticket creation | Open a job ticket in your tracker. |
| 2 | Job requisition | Collect or confirm the JD; complete the requisition form with all requirements. |
| 3 | Internal sourcing | Search your own candidate database; shortlist the top 5; review earlier screening notes and feedback. |
| 4 | Job posting | Write the post from a standard template; publish on job boards, LinkedIn and relevant communities. |
| 5 | Screening preparation | Prepare screening questions from the JD's must-haves. |
| 6 | Phone screening | Hold first calls; record answers in the screening tracker. |
| 7 | Shortlisting | Compile the notes; select the top 3 best-fit profiles. |
| 8 | Submission | Share the shortlisted profiles with the hiring manager or client. |

Outputs:
- **Output 1:** a screened-candidate report aligned to the JD.
- **Output 2:** a turnaround-time (TAT) report covering every step.

To produce the TAT report, record a timestamp when each step starts and ends for each role.
TAT per step is end minus start. Store the timestamps, not the durations.

## Outputs

- An inline SVG flowchart.
- A standalone `recruitment_process_flowchart.html` with embedded CSS and hard-coded colours, so
  it prints and renders anywhere.
- On request, the same chart in a document or a slide.

## Steps

1. **Normalise the steps.** Turn each step into a number, a title and no more than 3 detail
   lines. Merge extra detail into the two most representative lines. Done when every step fits
   that shape.
2. **Find the outputs.** Treat any "Outputs" or "Deliverables" section as terminal cards that
   branch from the final step. Done when outputs are separate from steps.
3. **Lay out the chart.** Vertical, 760 px wide canvas, 400 px wide step boxes centred, a START
   pill at the top. Put a numbered circle (radius 16) in the accent colour on the left edge of
   each box. Title at 15 px semibold, detail lines at 12 px in a muted grey. Box height: 80 px
   for one detail line, 96 px for two, 115 px for three. Leave 28 px between boxes and join them
   with vertical arrows.
4. **Branch the outputs.** From the final step, run a horizontal line out to the output cards.
   Give them a dashed accent-colour border so they read as deliverables, not steps. Add an END
   pill if useful.
5. **Handle the special cases.**
   - 10 or more steps: switch to a two-column zig-zag, keeping total height under about 1,400 px.
   - Decision points ("if they pass the phone screen, otherwise..."): use a diamond with
     labelled Yes and No branches.
   - Separate swimlanes (recruiter vs client actions): use a second colour only then.
6. **Render and save.** Show the SVG inline if your environment can render it, then write the
   standalone HTML file with colours as fixed hex values. Done when the HTML file opens and
   prints correctly on its own.
7. **Reply briefly:** one line of summary and the file location.

## Quality checks

- One accent colour, unless there are swimlanes.
- Every step box is readable at print size; nothing overlaps.
- The chart and file name contain no client names, contact details, credentials or pricing.

## Related skills

- [job-description-writer](../job-description-writer/SKILL.md) covers step 2.
- [job-posting-campaign](../job-posting-campaign/SKILL.md) covers steps 3-4.
- [cv-vs-jd-evaluation](../cv-vs-jd-evaluation/SKILL.md) and
  [candidate-shortlist-comparison](../candidate-shortlist-comparison/SKILL.md) cover steps 6-7.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
