---
name: hr-letter-generator
description: Drafts standard HR letters from reusable templates (offer, internship, confirmation of employment, experience, and employment verification for banks or visas), filling in the employee's details and leaving company details as placeholders for HR to review. Use when someone says "create an offer letter", "draft a confirmation letter", "experience letter for", "salary certificate", "bank letter", "internship letter" or "letter for [name]".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: services-ops
---

# HR Letter Generator

HR letters are repetitive, but each one carries legal weight. A wrong date, salary or notice
period in an offer letter can be binding. This skill keeps a small set of approved templates and
fills them in mechanically. It asks for any missing employee detail instead of guessing, and it
never adds clauses the template does not contain. Company-side details stay as visible
placeholders so a person checks them before anything is signed.

> **Have local counsel review every template before first use.** These templates are generic
> starting points, not legal advice. Notice periods, probation rules, at-will employment,
> benefits wording and statutory references differ by country and state. In some places
> "at-will" employment does not exist at all.

## When to use

- A candidate has accepted verbally and needs a written offer.
- An employee finishes probation, leaves, or asks for a letter for a bank, landlord or visa.
- An intern is joining for a fixed period.

## Inputs

| Letter | Template | Required details |
|---|---|---|
| Offer letter | [templates/offer-letter.md](templates/offer-letter.md) | Full name, role, start date, gross pay and period, hours per week, probation length, notice period. Optional: commission or overtime clause, monthly KPI clause. |
| Internship letter | [templates/internship-letter.md](templates/internship-letter.md) | Full name, role, start and end date, stipend, mode (onsite, remote, hybrid), notice period. |
| Confirmation of employment | [templates/confirmation-letter.md](templates/confirmation-letter.md) | Full name, role, probation length, probation end date, effective date. |
| Experience letter | [templates/experience-letter.md](templates/experience-letter.md) | Full name, role, start and end date, two or three lines on the role. |
| Employment verification | [templates/employment-verification-letter.md](templates/employment-verification-letter.md) | Full name, role, start date, pay and period, purpose (bank account, loan, visa, tenancy). |

Some countries also need a national ID number or a parent's name on these letters. Add them only
where local practice requires it.

Company-side placeholders, always left visible for HR: `[Company Name]`, `[Company Address]`,
`[Signatory Name]`, `[Signatory Title]`, `[HR Contact]`. The date of issue defaults to today.

## Outputs

One letter as an editable document (Word or similar), named
`<Letter type> - <Full name> - <YYYY-MM-DD>`, plus a short note listing any default the skill
applied.

## Steps

1. **Identify the letter.** If the user has not said which letter, ask. Done when one template
   is chosen.
2. **Collect the details.** Ask for every required detail that is missing. Never invent employee
   data. If only a first name or nickname is given, ask for the full legal name. Done when every
   `{{placeholder}}` in the template has a value.
3. **Validate and format.**
   - Dates: one unambiguous format throughout, for example `15 Apr 2026`.
   - Money: currency code plus thousands separators, for example `USD 4,500` or `EUR 3,200`.
     State the pay period (per month, per year, per hour).
   - Pay given without "gross" or "net": assume gross and say so in your reply.
   - Probation length missing on an offer: default to 3 months and say so.
   - Contract term missing on a fixed-term document: ask. Never default a term.

   Done when every value is in its final format.
4. **Fill the template.** Replace placeholders only. Do not add benefits, perks or clauses that
   are not in the template. Optional clauses are included only when the user supplies them.
   Done when no `{{...}}` remains and every `[...]` company placeholder is still visible.
5. **Format the document.** A4 or Letter, 1-inch (2.5 cm) margins, a plain sans-serif body at
   11 pt, the title centred and bold, 6 pt after each paragraph, and a signature block at the
   end. Use the company letterhead if the user provides one.
6. **Ask where to save it,** then deliver the file with a one-line summary and the list of
   defaults applied. Never send a letter to the employee yourself. HR reviews and signs it first.

## Quality checks

- The name, role, dates and pay in the letter match the inputs exactly.
- No clause appears that is not in the template.
- Company placeholders are still visible for HR to fill in.
- The letter does not promise benefits the business has not confirmed. Mark any doubt
  `[needs confirmation]`.

## Pitfalls

- **Long-form employment or contractor agreements.** This skill covers letters, not contracts.
  Agreements with confidentiality, IP assignment, non-solicit or termination clauses need a
  template drafted by a lawyer for your jurisdiction.
- **Bank and visa letters stating net pay.** Banks often want gross. Ask what the recipient needs.
- **Experience letters that judge performance.** Keep them factual (role, dates, duties) unless
  the business has decided to give a reference.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
