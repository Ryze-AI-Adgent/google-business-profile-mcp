# Examples

**Data:** synthetic files for two fictional furniture repair shops in Springfield, Oak Street and River Road, on the fictional site `example.com`. No real business, account or assistant answer.

| File | What it is | Used by |
|---|---|---|
| [sample-listing.csv](data/sample-listing.csv) | What each listing shows next to what the owner confirms is correct today | gbp-audit, local-seo-audit |
| [sample-performance.csv](data/sample-performance.csv) | Calls, direction requests, website clicks and bookings for two 28-day periods (30 Sep to 27 Oct and 28 Oct to 24 Nov 2026) | gbp-audit |
| [sample-reviews.csv](data/sample-reviews.csv) | 26 review rows from the last 30 days, with one duplicate, one edited review, one review from another site and one row with an unknown rating | gbp-audit, review-reply |
| [site/home.html](data/site/home.html), [site/oak-street.html](data/site/oak-street.html), [site/river-road.html](data/site/river-road.html) | Saved pages of the website | local-seo-audit, local-ai-visibility |
| [site/pages.txt](data/site/pages.txt), [site/robots.txt](data/site/robots.txt) | Page list from the sitemap; robots.txt | local-seo-audit, local-ai-visibility |
| [sample-map-pack.csv](data/sample-map-pack.csv) | Top 3 map results and Oak Street for two searches from the shop, 24 Nov 2026 | map-pack-compare |
| [sample-listings-nap.csv](data/sample-listings-nap.csv) | Oak Street's name, address, phone and hours on the website, Google, Bing Places, Apple and Yelp | local-ai-visibility |
| [sample-assistant-answers.md](data/sample-assistant-answers.md) | Six assistant answers recorded by the owner (synthetic) | local-ai-visibility |

**Planted problems:** no Thanksgiving special hours at Oak Street, a wrong Thursday opening time, a booking link that opens "page not found", two swapped digits in River Road's phone number; a wrong phone in the home page footer, hours that load only through a script, two location pages with the same text, one markup block for both shops; a competitor with 14 five-star reviews in one day; two AI crawlers blocked, Saturday "closed" on Bing Places and an old address on Yelp.

**Questions:** the exact prompts are in `tests/<skill>/prompt.md`. The report date is 25 November 2026.

## Sample runs

- [Profile audit and review replies](real-run.md)
- [Local SEO audit](real-run-local-seo.md)
- [Google Maps comparison](real-run-map-pack.md)
- [Local AI visibility](real-run-ai-visibility.md)

Codex ran all five version 1.1.0 procedures on the sample files. See each skill’s log in [tests](../tests/README.md) for what matched and what differed.
