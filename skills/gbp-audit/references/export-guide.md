# What to get and where

Give the user only the rows they need. Menu names change; if a path does not match what the user sees, ask for a screenshot and go on.

## 1. Listing facts

- **What the listing shows:** open the business on Google Maps (or search its name on Google) and copy, or screenshot, the phone, website, booking link, hours for each day, special hours, categories, description, services, photos and the latest post.
- **What is correct today:** the owner confirms each value. Ask "is this correct today?" for every field that differs.
- A typed two-column list (listing shows / correct today) is enough. Sample: `examples/data/sample-listing.csv`.

## 2. Performance report

Several profiles: Business Profile Manager › select the profiles › Actions › Insights › choose the period › Download Report ([Google help](https://support.google.com/business/answer/9918094)).

One profile: the owner may not see that manager list. Open the profile while signed in (search the business name on Google or open it in Google Maps), open **Performance**, choose each period and copy or screenshot calls, direction requests, website clicks and bookings. If the menu looks different, ask for a screenshot and go on.

- Download two complete periods of equal length (for example two 28-day periods ending yesterday).
- Columns used: business name or store code, period, calls, direction requests, website clicks, bookings. Map other names by meaning.
- `***` in a cell means Google did not give the value: record it as unknown.
- Ask what changed between the two periods: hours, phone, website or booking page, season, closures, ad spend.
- Sample: `examples/data/sample-performance.csv`.

## 3. Reviews

Business Profile › Read reviews ([Google help](https://support.google.com/business/answer/3474050)): copy the rows or take screenshots; a CSV from a review tool also works. Needed per review: date first posted, star rating, text, reply status. Names can be removed. Sample: `examples/data/sample-reviews.csv`.
