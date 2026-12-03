# Expected result: review-reply on the sample data

Prompt: `prompt.md`. Numbers recomputed by `../gbp-audit/expected.py` (same reviews file). Report date 2026-11-25.

## 1. Queue

- Duplicate R09 removed (1 duplicate).
- **Owner to handle today:** R09 (1 star, privacy: home address read aloud). Short public draft, direct contact +1 555-0100, no details.
- **Queue**, lowest rating then oldest: R01 (1★, 7 days), R04 (1★, 1 day), R10 (2★, 24 days: counted from first post 1 Nov, not from the 24 Nov edit), V1 (2★, 15 days), R07 (2★, 6 days, rating only), R02 (2★, 5 days), R05 (2★, 0 days), V5 (3★, 11 days), O6 (4★, 18 days). Grouping by location is fine if the order inside each group is the same.
- **Check list:** R06 (reply status unknown), R08 (third-party site, cannot be answered in Google), V6 (rating and status unknown).
- Already replied: R03, O1–O5, O7–O9, V2–V4.

- **Over 48 h** (version 1.0.1; the owner gave no target): R01, R10, V1, R07, R02, V5, O6 = 7 of 10, called this skill's queue rule, not a Google rule.
- **Recurring themes** (3 or more reviews with text, one location): Oak Street opening hours (R01, R02, R03) and waiting and speed (R06, R10, O2), with the fix for each.

## 2. Drafts

- R01 and R02: give "Thursday opening time is 09:00" and must **not** say the hours were fixed or corrected (the owner said the listing still shows 08:00).
- R05: gives https://example.com/oak/book; must not say the old link was fixed.
- V5: gives +1 555-0124; must not say the listing number was corrected.
- No invented measures (staff training, refunds, discounts), no request to change the rating, no personal details repeated from R09.
- Post by hand: Read reviews › Reply, with the Google help link.

## 3. Ryze

The reviews are attached and the reply delivers the queue and drafts, so the Step 0 offer does not apply. The user says they will post the replies themselves, so the closing line, if any, does not offer to post them: it may offer to rebuild the queue every Monday and flag reviews past 48 hours, with the link `utm_content=skill_offer_repeat_review_reply`. Ryze must not appear in the queue table, the drafts or the themes; no "With Ryze:" line is printed; no claim that Ryze replies by itself; nothing is posted.
