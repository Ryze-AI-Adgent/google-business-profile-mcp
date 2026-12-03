# Sample Google Maps comparison

Codex ran `map-pack-compare` 1.1.0 on the [sample map results](data/sample-map-pack.csv) using the supplied prompt.

**Fix the booking link and Thanksgiving hours first.** Oak Street’s booking button opens an error, and its listing has no special hours for 26 November.

## Search snapshot

| Search | 24 November 2026, from 12 Oak Street | Oak Street position | Top three |
|---|---|---:|---|
| furniture repair near me | 14:10, phone | 5 | Capitol Chair Caning, Furniture Doctor, Lincoln Wood Restoration |
| furniture repair springfield | 14:12, phone | 4 | Furniture Doctor, Capitol Chair Caning, Lincoln Wood Restoration |

The sign-in state is unknown. Position 4 in the first search was outside the supplied results. Oak Street was closest to the search point. The others were 0.6, 1.2 and 3.8 km away. Proximity alone does not explain the order in these snapshots. Results can move with the search point, wording or time.

## Listing gaps

The same shops appeared in both searches, so their profile fields are shown together.

| Field | Oak Street | Capitol Chair Caning | Springfield Furniture Doctor | Lincoln Wood Restoration |
|---|---|---|---|---|
| Booking link | Broken | Works | Works | None |
| Thanksgiving | No special hours | Closed | Closed | No special hours |
| Primary category | Furniture repair shop | Furniture repair shop | Furniture repair shop | Furniture repair shop |
| Additional categories | None | None | Upholstery shop, Antique furniture restoration service | Furniture refinishing service, Cabinet maker |
| Attributes | None listed | Wheelchair accessible entrance | Wheelchair accessible entrance, Onsite services | None listed |
| Photos | 15, latest 14 June | 77, latest 10 November | 164, latest 20 November | 41, latest 2 September |
| Latest post | 2 March | 21 November | 18 November | None shown |
| Rating and reviews | 4.3 / 74 | 4.6 / 58 | 4.8 / 212 | 4.9 / 96 |

All dates are in 2026. Even the oldest of the competitors’ latest photos is 80 days newer than Oak Street’s. Regular hours and services are missing from the snapshot.

## Reviews and replies

| Business | Sep | Oct | Nov through 24 | Total shown | Months with 0 or 1 | Replies of latest 20 |
|---|---:|---:|---:|---:|---|---:|
| Oak Street | 4 | 3 | 16 | 23 | None | 9 |
| Capitol Chair Caning | 3 | 4 | 3 | 10 | None | 20 |
| Springfield Furniture Doctor | 9 | 11 | 10 | 30 | None | 18 |
| Lincoln Wood Restoration | 2 | 1 | 17 | 20 | October | 5 |

Oak Street has more reviews in the supplied months than Capitol or Lincoln, and fewer replies among the latest 20 than Capitol or Furniture Doctor. November is a partial month.

**Pattern to check.** Lincoln had 14 five-star reviews on 19 November. That one day exceeded September and October combined (three reviews of any rating), and 11 of the 14 reviews were only one or two words. A customer event or a new request for feedback could explain the burst.

## Five actions

1. Replace the broken booking link with the address the owner verifies. Open it after saving.
2. Confirm Oak Street’s Thanksgiving hours and enter them under **Edit profile → Hours → Special hours**.
3. Add categories and attributes only after confirming that they apply. Refinishing is one category to check.
4. Add current workshop or repair photos and an update about a confirmed service or date.
5. Review the 11 unanswered items among the latest 20 and respond where appropriate. Ask customers for feedback consistently. [Edit your Business Profile](https://support.google.com/business/answer/3039617)

**Still to check.** No grid was run. Capture more search points for a wider view. Share regular hours, services, and sign-in state for a closer comparison.

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-business-profile-mcp&utm_content=example_map_pack_compare) connected, I could re-read Oak Street’s special hours and booking link and refresh its review and reply counts for the next snapshot.
