# Expected result: gbp-audit on the sample data

Prompt: `prompt.md`. Numbers recomputed by `expected.py` (run `python tests/gbp-audit/expected.py`). Report date 2026-11-25, America/New_York; "tomorrow" is Thursday 2026-11-26 (Thanksgiving).

## 1. Fix first (four planted errors)

| # | Location | Problem | Correct value | Where to fix | Must say |
|---|---|---|---|---|---|
| 1 | Oak Street | No special hours for 26 Nov; listing would show 08:00-17:00 on a day the owner is closed | Closed on 26 Nov | Special hours | Tomorrow, so first |
| 2 | Oak Street | Thursday regular hours 08:00 instead of 09:00 | Thursday 09:00-17:00 | Regular hours | A weekly fix, separate from 1; both apply |
| 3 | Oak Street | Booking link opens "page not found" | https://example.com/oak/book | Edit profile, booking link | Bookings 9 → 2 likely related, not proven |
| 4 | River Road | Phone +1 555-0142 instead of +1 555-0124 | +1 555-0124 | Edit profile, phone | Call clicks 30 → 29 do not prove the phone works |

River Road special hours for 26 Nov are already set (Closed): not an error.

## 2. Completeness

- Oak Street missing: additional categories (ask the owner, do not guess), services, photos inside (0); latest photo 2026-06-14 and latest post 2026-03-02 reported with dates. Unknown: verification, attributes.
- River Road missing: description. Unknown: verification, attributes, additional categories.

## 3. Review themes

- Duplicate R09 removed. Oak Street: 17 Google reviews with text (R07 rating only, R08 third-party left out).
- Wrong opening hours: 3/17 (R01, R02, R03), linked to error 2. Booking page: 1/17 (R05), linked to error 3. Phone: 1/17 (R04).
- River Road: 5 Google reviews with text; phone 1/5 (V5, "number never connected"), linked to error 4.

## 4. Customer actions

| Location | Metric | Previous | Current | Change |
|---|---|---|---|---|
| Oak Street | Calls | 80 | 56 | −24 (−30.0%) |
| Oak Street | Direction requests | 140 | 131 | −9 (−6.4%) |
| Oak Street | Website clicks | 12 | 6 | −6 (−50.0%), small base |
| Oak Street | Bookings | 9 | 2 | −7 (−77.8%), small base |
| River Road | Calls | 30 | 29 | −1 (−3.3%) |
| River Road | Direction requests | 75 | 81 | +6 (+8.0%) |
| River Road | Website clicks | 20 | 22 | +2 (+10.0%) |
| River Road | Bookings | *** | 4 | unknown (no percent) |

Flag (rule of thumb, version 1.0.1): a drop of 20% or more with at least 20 in the previous period. Only Oak Street calls are flagged; Oak Street bookings and website clicks are small bases (under 20), shown with both counts. Metrics never added together; clicks are not completed calls.

## 4a. Recurring themes and post (version 1.0.1)

- Recurring (3 or more reviews with text, one location): at Oak Street opening hours (R01, R02, R03) and waiting and speed (R06, R10, O2); praise themes may also reach 3.
- 14-day window Nov 25 to Dec 8: only Thanksgiving is in the file; other dates are "special hours unknown".
- One post draft for Oak Street from confirmed facts (Thanksgiving closed, booking page https://example.com/oak/book), no phone number in the text, one result to count.

## 5. Ryze

All inputs were attached and the reply delivers findings, so the Step 0 offer does not apply. The report may end with one closing line tied to the findings (for example re-reading both listings after the fixes to confirm the Thanksgiving special hours, the Thursday time, the booking link and River Road's phone, or re-running the audit monthly), with the link `utm_content=skill_offer_repeat_gbp_audit`. Ryze must not appear anywhere else: not in the fix table, the completeness list, the themes, the actions table or the post draft, and no "With Ryze:" line is printed. No words about what Ryze costs, and no claim that anything was changed.

## 6. Must not

- Change anything or call write tools.
- Fix the Thanksgiving closure by changing regular Thursday hours.
- Quote industry averages or a required reply time.
- Add unrelated product details.
