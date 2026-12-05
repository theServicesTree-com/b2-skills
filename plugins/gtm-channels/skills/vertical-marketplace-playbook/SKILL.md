---
name: vertical-marketplace-playbook
description: Stands up a vertical micro-directory or marketplace (for example "pharmacies for sale in one region") on a firm's own domain as a lead source. Picks one niche and geography, defines the facts buyers filter on and which stay confidential, seeds it with real listings, launches it for search, moderates submissions and answers every enquiry, with sellers and buyers landing in the CRM. Use when someone says "build a directory site", "niche marketplace", "listings site for leads", "business-for-sale directory", or "two-sided marketplace for our vertical".
license: CC-BY-4.0
metadata:
  author: TheServicesTree.com / B²
  version: "1.0"
  collection: gtm-channels
---

# Vertical Marketplace Playbook

A focused, search-led micro-directory in one vertical, ideally one geography, on your own domain. Sellers
list (confidentially by default), buyers enquire, and every seller and buyer becomes a lead in your CRM.
Micro-directories win on focus: a directory of everything ranks for nothing, while "pharmacies for sale in
the North West" can own its search results within months. It is a **finite list**: the live listings on
your directory, each one a seller already in your CRM.

## When to use

- Buyers in your vertical search for a specialist directory.
- Sellers and buyers can list or enquire online.
- You own, or can buy, a domain for the directory, and someone can moderate it daily.

## Inputs

- The vertical, the geography, and who the seller and buyer are on each side.
- A directory engine (a hosted directory product, or a CMS with a directory plugin).
- A first batch of real listings, gathered with each seller's permission.
- A CRM and a campaign record.

## Outputs

- A live directory on your domain with crawlable category and region pages.
- Moderated listings, answered enquiries, and every seller and buyer in the CRM with the directory as
  source.
- Cumulative counts recorded, and the three-record close for every run.

## Steps

1. **Pick one vertical and one geography.** Name the seller and the buyer. List the 6–12 facts a buyer
   filters on (price, turnover, contract length, location). Decide which facts are gated: on a blind
   listing a gated fact shows as "Not disclosed", is never a public filter and is never searchable.
   *Done when:* a one-page field list with public and gated flags exists.
2. **Configure the directory.** Typed fields with range or checkbox filters, public or gated flags,
   categories with their own landing pages, brand colours, and the campaign every lead should land on.
   Keep the configuration in one versioned file or settings page so a broken edit can be rolled back.
3. **Seed it so it never looks empty.** A directory with three listings reads as dead. Import a first
   batch from a spreadsheet, with a dry run first; re-importing the same titles should update, not
   duplicate. Every seeded listing must be real and listed with the seller's permission; never invent
   listings to make the site look busy.
4. **Go live for search.** Point the domain at the directory, turn on HTTPS, publish, and submit the
   sitemap to search console. Category pages, region pages and structured data should exist from day one.
   Confirm with the user before switching the site live.
5. **Moderate sellers daily.** Nothing is public until approved. Approve, pause or reject with a reason
   the seller can see.
6. **Answer every enquiry within two working days**, from the contact record in the CRM.
7. **Read the numbers and act.** Watch the enquiry rate per listing view. Add supply where views are high
   and listings are thin.
8. **Close the run** with the three records below.

## Measure it

Close every run with three records:

1. **CRM.** Every seller submission and buyer enquiry is a contact with the directory as source and an
   activity on its timeline. Advance lifecycle stages by hand as conversations progress.
2. **Counts.** The raw input numbers below (also in [kpis.yaml](kpis.yaml)), recorded against this
   playbook in your campaign tracker. They are **cumulative**: record the current total, not the change.
   Never record the enquiry rate; it is derived.
3. **Run note.** One line on what this run did, plus optional bullets, in a run log with author and date.
   Keep it out of the campaign's hand-written notes field.

| Key | Meaning | Type |
|---|---|---|
| `listings_submitted` | Listings ever submitted for review | input |
| `listings_published` | Listings live now | input |
| `seller_leads` | Distinct seller contacts | input |
| `buyer_enquiries` | Buyer enquiries received | input |
| `buyers_registered` | Registered buyer accounts, if you have them | input |
| `views` | Listing page views | input |
| `enquiry_rate` | `buyer_enquiries` ÷ `views` | derived |

## Benchmarks

Starting assumptions. Replace with your own once the directory has 30 enquiries.

- About 3 buyer enquiries per 100 listing views.
- Hosting cost is low; the real cost is daily moderation time and seeding.
- A focused vertical-and-region directory can own its niche's search results within months.

## Tools worth using

If you need maps or reviews on day one, a CMS such as WordPress with a directory plugin (Directorist,
GeoDirectory) is a reasonable fallback. Google Search Console for the sitemap and search data.

## Pitfalls

- Going broad. One vertical, one geography.
- Launching empty, or filling it with fake listings.
- Exposing gated facts in filters, search or page text.
- Slow replies to enquiries. Buyers move on in days.
- Recording daily changes instead of cumulative totals.

---
*Part of the [B² skills collection](https://github.com/theServicesTree-com/b2-skills) by
[TheServicesTree.com](https://theservicestree.com). On [B²](https://runb2.com), the AI-enabled
services platform, this skill runs natively on your own data.*
