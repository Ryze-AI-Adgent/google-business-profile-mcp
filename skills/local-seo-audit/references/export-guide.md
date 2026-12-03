# Local SEO audit: what to collect and where

Give the user only the rows they need. Browser menus differ; if a step does not match, ask for a screenshot and go on.

## 1. Website pages

- **Saved HTML (best):** open the page, right-click › Save page as › "Web page, HTML only", or right-click › View page source and copy everything. The HTML holds both the visible text and the LocalBusiness markup (JSON-LD blocks start with `<script type="application/ld+json">`).
- **Which pages:** home page, each location page, the services page or pages, contact page.
- **Text or screenshots** also work, but markup cannot be checked from a screenshot: say so and mark markup "unknown".
- Samples: `examples/data/site/home.html`, `oak-street.html`, `river-road.html`.

## 2. Page list

Open `/sitemap.xml` on the site, or type the menu out. One line per page: address and title. Sample: `examples/data/site/pages.txt`.

## 3. Listing fields per location

From Google Maps or Business Profile: name, address or service area, phone, website link, hours per day, primary category. Same layout as the `gbp-audit` input; sample: `examples/data/sample-listing.csv`.

## 4. Correct values

The owner confirms name, address, phone and hours per location. Without them the skill can show mismatches but not which side is wrong.

## 5. Local links (optional)

A list typed by the owner: chamber or association membership, local press articles, sponsorships, local directories. The skill does not search for them.
