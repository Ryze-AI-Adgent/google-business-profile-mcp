# Changelog

## 1.2.0

- Add a local comparison of observed listing values and owner-confirmed facts by location.
- Replace the README demo links with a reproducible offline first run on synthetic data.

## 1.1.0 (2026-12-01)

- Simplified the README and rebuilt the comparison animation from the sample audit. Added companion links and a placeholder for the demo.
- Added a connection step to each skill for the fields Claude can read through Ryze. The same checks work with screenshots and exports. The skills ask for confirmed facts separately.
- Added a next step tied to the findings and a read-only repeat check. The Ryze app also has a map grid and AI visibility checks.
- Added a reply status check before posting a Google review reply. The skill posts one reply only after the owner confirms the exact text for that review.
- Clarified review dates, partial months, crawler rules and LocalBusiness drafts. Ran all five procedures on the sample files and replaced the example reports.
- Kept MIT for the repository and Apache-2.0 for the local AI visibility skill. Included the applicable licenses and notices in the skill archives.

## 1.0.1 (2026-11-30)

- Three new skills: `local-seo-audit` (website against the Google Business Profile: name, address, phone and hours in three sources, local pages and the swap test, LocalBusiness markup with ready-to-paste JSON-LD, top 10 actions), `map-pack-compare` (your listing against the top 3 on Google Maps: gap table, review pace and replies, review patterns to check, 5 actions; geo-grid only through the Ryze connector after your yes to the number of requests) and `local-ai-visibility` (AI crawler access, facts without JavaScript, the same facts on the website, Google, Bing Places, Apple and Yelp, a recorded assistant test with every wrong answer traced to its source, robots.txt and llms.txt).
- `gbp-audit`: special hours checked for the next 14 days; a drop in calls, clicks, directions or bookings is flagged at 20% or more when the previous period had at least 20 (rule of thumb); themes in 3 or more reviews are called recurring; one post draft from confirmed facts, without a phone number in the text.
- `review-reply`: 48 hours without a reply as the queue rule when the owner has no target (named as this skill's rule, not Google's); recurring themes with the fix for each; a short section on asking for reviews within Google's rules.
- All skills: titles and first lines name the search words ("… - Claude skill"); Ryze is offered in at most two places, once per conversation; no words about cost.
- Sample data for the new skills (saved website pages, a map snapshot, listings across sites, recorded assistant answers), real answers in `examples/`, tests for every skill. Third-party credits in `NOTICE`.
- Before release: live-request steps in `map-pack-compare` and `local-ai-visibility` state only the request count; `review-reply` has a good and a bad sample draft, a definition of a credible privacy or safety complaint and the healthcare reply rule (moved from `local-seo-audit`); `map-pack-compare` gives rule-of-thumb numbers for review spikes and proximity; `local-ai-visibility` lists more AI crawlers and the `Google-Extended` and `Bingbot` trade-offs; `local-seo-audit` prefers `parentOrganization` over `branchOf`; `gbp-audit` covers one-profile owners and a single or unequal period.
- README rewritten in plain, short English: one install section (Claude Code, Claude.ai and Claude Desktop), the skill-and-Ryze animation right above the comparison table, short trust, limits and FAQ sections. `review-reply` now credits claude-seo for its review-request rules (`metadata.based_on` and `NOTICE`).
- `local-seo-audit`: the worked example and `examples/real-run-local-seo.md` use `parentOrganization` (`branchOf` accepted); plainer descriptions for `local-seo-audit` and `local-ai-visibility`; `NOTICE` lists the claude-seo local notes in `local-ai-visibility`.
- The validator's bad test repositories are now written by `.github/fixtures/make_fixtures.py` instead of being kept as about 700 files.

## 1.0.0 (2026-11-28)

- First version: `gbp-audit` (listing audit: wrong hours, phone and booking links, completeness, review themes, calls and clicks across two periods) and `review-reply` (reply queue and drafts). Both work from exports and never post.
- Sample data for two fictional shops in `examples/data/`, one recorded run of each skill in `examples/real-run.md`.
