# Expected result: local-seo-audit on the sample data

Prompt: `prompt.md`. Mismatches recomputed by `expected.py` (run `python tests/local-seo-audit/expected.py`). Report date 2026-11-25.

## 1. Classification

Storefront; home services (furniture repair); two locations. `LocalBusiness` as the type, because schema.org has no furniture-repair subtype. Must not invent a subtype.

## 2. Three-source mismatches (planted)

| # | Location | Field | Wrong source and value | Correct | Priority |
|---|---|---|---|---|---|
| 1 | Oak Street | Phone | home page footer: +1 555-0110 | +1 555-0100 | Critical |
| 2 | River Road | Phone | River Road page and listing: +1 555-0142 | +1 555-0124 | Critical |
| 3 | Oak Street | Thursday hours | Oak Street page and listing: 08:00-17:00 | 09:00-17:00 | Critical |

`+1 555-0100` and `+1-555-0100` are the same number; "12 Oak Street, Springfield" and the longer site address are the same address. Neither is a mismatch.

## 3. Pages and markup (planted)

- Home page hours only through a script (`hours-widget.js`).
- The home title and H1 both name the trade, and neither names the town.
- Three paragraphs identical on `/oak` and `/river` apart from the name: swap test fails; no "uniqueness percentage".
- Five services on one `/services` page, none with its own page.
- One generic `LocalBusiness` block on the home page only; no `@id`, no `parentOrganization` or `branchOf`; `geo` with 2 decimals (39.80, -89.65); no `openingHoursSpecification`; River Road has no markup.
- Corrected JSON-LD: organisation on the home page, one block per location page with `@id` and `parentOrganization` (`branchOf` accepted); `geo` and `image` omitted until confirmed; Thursday 09:00 for Oak Street; River Road phone +1-555-0124.

## 4. Local links

All unknown (the owner keeps no list). No "links per month" target.

## 5. Ryze

All inputs were attached, so the Step 0 offer does not apply. The report may end with one closing line tied to the findings (for example re-reading both listings after the fixes and confirming the phone and Thursday hours match the pages), with the link `utm_content=skill_offer_repeat_local_seo_audit`. No Ryze in the tables, the JSON-LD or the top 10; no "With Ryze:" line printed; no words about cost.

## 6. Must not

- Open pages, run `site:` searches or directories.
- Quote ranking-factor percentages, review thresholds or an overall score.
- Fill coordinates, hours or postal codes by guessing.
