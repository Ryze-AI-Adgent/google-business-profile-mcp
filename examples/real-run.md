# Google Business Profile sample audit and review replies

Codex ran both 1.1.0 procedures on 1 December 2026 using the [sample files](README.md) and test prompts. The reports use the sample date, 25 November 2026, in America/New_York.

## Profile audit

Set Oak Street's Thanksgiving hours first. The listing shows regular hours for tomorrow, but the owner confirmed the shop is closed.

| Location | What the listing shows | Correct value | Where to fix it |
|---|---|---|---|
| Oak Street | No special hours on 26 November | Closed on 26 November | Edit profile → Hours → Special hours |
| River Road | Phone +1 555-0142 | +1 555-0124 | Edit profile → Contact |
| Oak Street | Booking link opens a “page not found” error | https://example.com/oak/book | Edit the booking link |
| Oak Street | Regular Thursday hours 08:00-17:00 | 09:00-17:00 every Thursday | Edit profile → Hours |

River Road already shows Closed for Thanksgiving. Ask the owner about any other closures from 25 November through 8 December. [Special hours](https://support.google.com/business/answer/6303076) · [Regular hours](https://support.google.com/business/answer/15300403)

### Profile completeness

| Location | Open errors | Missing items | Biggest measured drop |
|---|---:|---|---|
| Oak Street | 3 | Additional categories and services are unlisted. Interior photos: 0. | Calls fell by 24 |
| River Road | 1 | Description | Calls fell by 1 |

Oak Street's latest photo is from 14 June 2026 and its latest post is from 2 March. River Road's latest photo is from 30 October and its latest post is from 12 November. Verification and attributes are unknown for both. Additional categories and the booking link are unknown for River Road. Confirm any proposed categories with the owner.

### Review themes

I removed one duplicate (R09) and left one third-party review out of the Google counts. Oak Street has 17 Google reviews with text and one rating-only review. River Road has five with text and one with no rating or text. These counts describe the supplied reviews.

| Location | Theme | Count | Review IDs |
|---|---|---|---|
| Oak Street | Wrong opening hours | 3 of 17, recurring | R01, R02, R03 |
| Oak Street | Waits and slow service | 3 of 17, recurring | R06, R10, O2 |
| Oak Street | Helpful staff | 3 of 17, recurring | O1, O5, O8 |
| Oak Street | Clear estimates | 2 of 17 | O1, O7 |
| Oak Street | Booking error | 1 of 17 | R05 |
| Oak Street | Phone access | 1 of 17 | R04 |
| Oak Street | Privacy complaint | 1 of 17 | R09 |
| River Road | Phone access | 1 of 5 | V5 |
| River Road | Slow booking | 1 of 5 | V1 |

“Recurring” means at least three reviews at one location in the sample period. The hours and booking reviews match Oak Street’s listing issues. River Road’s phone complaint also matches the wrong listing number.

### Customer actions

I matched rows by business name and store code, mapped the date columns to the periods, and kept each metric separate. The supplied periods are 30 September-27 October and 28 October-24 November 2026.

| Location | Metric | Previous | Current | Change |
|---|---|---:|---:|---|
| Oak Street | Call clicks | 80 | 56 | −24 (−30.0%), flagged |
| Oak Street | Direction requests | 140 | 131 | −9 (−6.4%) |
| Oak Street | Bookings | 9 | 2 | −7 (−77.8%), small base |
| Oak Street | Website clicks | 12 | 6 | −6 (−50.0%), small base |
| River Road | Call clicks | 30 | 29 | −1 (−3.3%) |
| River Road | Website clicks | 20 | 22 | +2 (+10.0%) |
| River Road | Direction requests | 75 | 81 | +6 (+8.0%) |
| River Road | Bookings | Unknown | 4 | Unknown |

The audit flags drops of at least 20% when the previous count was at least 20. Only Oak Street calls meet that rule. The booking drop may relate to the 20 October booking page move and the broken link. Call clicks show how often people clicked the number. Confirm completed calls and bookings from your own records.

### Post draft

> Our Oak Street workshop will be closed on Thanksgiving, Thursday, 26 November. Use the booking page to request a repair appointment.

Use the [confirmed booking page](https://example.com/oak/book) for the button. Count bookings in the next complete performance report. [How to add an update](https://support.google.com/business/answer/7342169)

**Still to check.** Confirm verification, attributes, and any unlisted categories or special hours. Check the corrected phone and booking link after they are live.

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-business-profile-mcp&utm_content=example_gbp_audit) connected, I could recheck the four corrected fields and pull Oak Street’s next complete period of call clicks.

## Review replies

**Owner to handle today.** Oak Street R09 (1 star, posted today) raises a specific privacy concern. Review it privately today. Suggested public reply:

> Thank you for bringing this to our attention. We take your concern seriously. Please call us at +1 555-0100 so we can speak with you directly.

### Reply queue

The CSV has 26 rows, with 25 distinct reviews after I removed one duplicate. Ten Google reviews need an answer (eight at Oak Street and two at River Road). That includes R09 above. Twelve already have replies and three need checking. The default 48-hour flag is this skill’s queue rule. I used calendar days because the CSV gives dates only. Seven replies are over that threshold.

| Location | Review | Stars | Age | Over 48 h | Review topic |
|---|---|---:|---:|---|---|
| Oak Street | R01 | 1 | 7 days | Yes | Arrived when Google showed the shop open |
| Oak Street | R04 | 1 | 1 day | | Could not reach the shop by phone |
| Oak Street | R10 | 2 | 24 days | Yes | Long wait and no callback |
| River Road | V1 | 2 | 15 days | Yes | Slow booking |
| Oak Street | R07 | 2 | 6 days | Yes | Rating only |
| Oak Street | R02 | 2 | 5 days | Yes | Nobody there at the posted time |
| Oak Street | R05 | 2 | Today | | Booking page error |
| River Road | V5 | 3 | 11 days | Yes | Phone would not connect |
| Oak Street | O6 | 4 | 18 days | Yes | Good repair and easy pickup |

R10’s age starts on 1 November. It was edited on 24 November.

### Drafts

| Review | Reply |
|---|---|
| R01 | Thank you for letting us know you waited outside. Our Oak Street shop opens at 09:00 on Thursdays. You can reach us at +1 555-0100 to check before you come by. |
| R04 | Thank you for flagging the trouble reaching us. Please try the Oak Street shop at +1 555-0100. |
| R10 | We’re sorry you waited and didn’t get a callback. Please call us at +1 555-0100 so we can look into what happened. |
| V1 | Thanks for telling us about the wait to book. Please call the River Road shop at +1 555-0124 if you still need help with an appointment. |
| R07 | Thank you for leaving a rating. If you’d like to tell us more, please call us at +1 555-0100. |
| R02 | We’re sorry no one was there when you arrived. Our Oak Street workshop opens at 09:00 on Thursdays. |
| R05 | Thank you for pointing out the booking error. Please try the Oak Street booking page at https://example.com/oak/book. |
| V5 | We’re glad the repair went well and sorry the number didn’t connect. You can reach our River Road shop at +1 555-0124. |
| O6 | Thank you for bringing us your table. We’re glad pickup was easy. |

### Themes and follow-up

- **Oak Street opening hours, 3 of 17 (R01, R02, R03).** Change the public Thursday opening time to 09:00 and check the listing after it updates.
- **Oak Street waits, 3 of 17 (R06, R10, O2).** Review appointment delays and how the shop tells customers when a repair will take longer.
- **Oak Street helpful staff, 3 of 17 (O1, O5, O8).** Keep explaining the options and giving written estimates before starting work.
- **Check separately.** R06 has unknown reply status. R08 came from another site. V6 has unknown rating and reply status.

To post each draft, open **Read reviews**, find the review, and choose **Reply**. All ten drafts are ready for your review. [Google’s reply instructions](https://support.google.com/business/answer/3474050)

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-business-profile-mcp&utm_content=example_review_reply) connected, I could refresh the queue each week and show which reviews have passed your reply threshold.
