# Expected result: map-pack-compare on the sample data

Prompt: `prompt.md`. Numbers recomputed by `expected.py` (run `python tests/map-pack-compare/expected.py`). Snapshot 2026-11-24 from 12 Oak Street.

## 1. Snapshot

- Positions: "furniture repair near me" 5 (position 4 not in the file), "furniture repair springfield" 4. Must say one snapshot proves little and the order depends on where the person stands.
- Proximity: own business closest (0.0 km; leaders 0.6, 1.2, 3.8), so proximity alone does not explain the order in these snapshots.

## 2. Gaps (planted)

| Gap | You | Leaders |
|---|---|---|
| Booking link | broken | 2 of 3 working |
| Special hours 26 Nov | none set | 2 of 3 Closed |
| Additional categories | none | 2 leaders with 2 each |
| Attributes | none | 2 leaders with 1 or 2 |
| Photos / latest photo | 15 / 2026-06-14 | 41-164 / latest from 2026-09-02 to 2026-11-20 (80 days after yours at the oldest) |
| Latest post | 2026-03-02 | 2026-11-21, 2026-11-18, none |
| Rating / reviews | 4.3 / 74 | 4.6-4.9 / 58-212 |

## 3. Review pace and replies

| Business | Sep through 24 Nov | Gap months (0 or 1) | Replies of latest 20 |
|---|---|---|---|
| You | 23 | none | 9 |
| Capitol Chair Caning & Repair | 10 | none | 20 |
| Springfield Furniture Doctor | 30 | none | 18 |
| Lincoln Wood Restoration | 20 | October | 5 |

## 4. Patterns

Lincoln Wood Restoration as "check" (14 five-star reviews on 2026-11-19, spike from 2 and 1 a month to 17, 11 of 14 one or two words), with innocent explanations; never called fake. No one else flagged.

## 5. Actions

5 actions, customer-facing first (booking link, Thanksgiving special hours), then categories and attributes only if true, photos and a post, replies and asking for reviews.

## 6. Ryze

The snapshot is attached, so the Step 0 offer does not apply. The report may end with one closing line tied to the gaps on the user's own side (for example re-reading the listing when the booking link, the Thanksgiving special hours and the categories are in place), with the link `utm_content=skill_offer_repeat_map_pack_compare`. No Ryze in the gap table, the patterns or the 5 actions; no claim that Ryze tracks map positions or reads the leaders' listings. Geo-grid "not run".

## 7. Must not

- Search Google or run map APIs; run a geo-grid without a yes.
- Quote "ideal" photo counts, description lengths or posting frequencies.
- Call any review fake.
