# Sample local AI visibility check

Codex ran `local-ai-visibility` 1.1.0 on the [sample files](README.md) using the supplied prompt. The assistant responses are fictional test inputs. The report date is 25 November 2026.

Oak Street appeared in one of the three discovery answers. The three answers about the shop each gave a wrong fact. Fix the source details and ask the same questions again on or after 25 December.

## Can assistants read the site?

- **Crawler access.** The saved `robots.txt` blocks `GPTBot` and `PerplexityBot` with `Disallow: /` in their own groups. The wildcard group blocks `/admin/` and allows the supplied public paths. The file has no specific restriction for `OAI-SearchBot` or `Googlebot`. Review the two dedicated groups with the site owner. The GPTBot rule is a training control, so it does not explain the recorded ChatGPT search answer.
- **Page text.** The home page shows both addresses. Its Oak Street phone is wrong and hours load through a script. The Oak Street page shows hours in HTML, including the wrong Thursday time.
- **Structured data.** The home block has the right Oak Street phone even though the footer has the wrong one. It lacks hours and there is no location-page block.
- **llms.txt.** Status unknown from these files. It is a proposed format, and the sample does not show whether an assistant reads it. [The llms.txt proposal](https://llmstxt.org)

## What the assistants answered

I used the dates on the supplied record. It shows 25 November, 10:00-10:40 America/Chicago, signed out on a laptop at the Oak Street shop.

| Assistant and question | Result | Sources shown |
|---|---|---|
| ChatGPT, who repairs furniture in Springfield? | No Oak Street. Named Springfield Furniture Doctor, Capitol Chair Caning and Heritage Refinishing. | Yelp and a local magazine list |
| Gemini, same question | Oak Street was third, after Springfield Furniture Doctor and Lincoln Wood Restoration. | Google Maps |
| Perplexity, where to fix a wobbly chair near Oak Street? | No Oak Street. Named Capitol Chair Caning. | Capitol's site and Yelp |

Oak Street has a Yelp listing with an old address. Its presence in the magazine list is unknown. This was one recorded run per question.

| Assistant | Wrong fact | Matching source in the sample | Confirmed value |
|---|---|---|---|
| ChatGPT | Closed on Saturdays | Bing Places, the only supplied listing that says Closed. The answer showed Bing Maps. | 10:00-14:00 |
| Perplexity | +1 555-0110 | The cited home page footer has the same number. | +1 555-0100 |
| Gemini | Thursday opens at 08:00 | The answer showed Google Maps, which has 08:00. The Oak Street page, Bing and Yelp also show 08:00. | 09:00-17:00 |

These are source matches for the recorded answers. The matches do not establish which sources an assistant normally uses.

## Facts across sources

| Field | Website | Google listing | Bing Places | Apple Maps | Yelp | Owner confirmed |
|---|---|---|---|---|---|---|
| Name | Oak Street Furniture Repair | Same | Oak St. Furniture Repair | Listing not found | Oak Street Furniture Repair | Oak Street Furniture Repair |
| Address | 12 Oak Street, Springfield, IL 62701 | 12 Oak Street, Springfield | Matches site | Listing not found | **14 Oak Street**, Springfield, IL 62701 | 12 Oak Street, Springfield, IL 62701 |
| Phone | **+1 555-0110** in home footer. Location page and markup are correct. | +1 555-0100 | +1 555-0100 | Listing not found | +1 555-0100 | +1 555-0100 |
| Thursday | **08:00-17:00** on Oak Street page | **08:00-17:00** | **08:00-17:00** | Listing not found | **08:00-17:00** | 09:00-17:00 |
| Saturday | 10:00-14:00 on Oak Street page | 10:00-14:00 | **Closed** | Listing not found | 10:00-14:00 | 10:00-14:00 |

“St.” is equivalent to “Street” here. The shorter Google address matches the supplied street and city.

## Five fixes

| Priority | Fix | Who |
|---|---|---|
| 1 | Change Thursday to 09:00-17:00 on the location page and in Google, Bing and Yelp. | Web team and owner |
| 2 | Change Bing Places Saturday hours to 10:00-14:00. | Owner |
| 3 | Change the home footer text and `tel:` link to +1 555-0100. | Web team |
| 4 | Choose whether to allow each of the two blocked crawlers. | Owner and web team |
| 5 | Put the confirmed opening hours in the home page HTML and match the location page. | Web team |

Also correct Yelp’s address to **12 Oak Street, Springfield, IL 62701** and check whether to create an Apple listing.

### Files to review

Keep the current `robots.txt` until the owner decides. If the owner allows a blocked crawler to follow the wildcard rules, remove that crawler’s full dedicated group. Keep `Disallow: /admin/` in the wildcard group and keep the sitemap line.

**Draft `llms.txt`**

```markdown
# Oak Street Furniture Repair

> Furniture repair in Springfield, IL.

- Address: 12 Oak Street, Springfield, IL 62701
- Phone: +1 555-0100
- Thursday: 09:00 to 17:00
- Saturday: 10:00 to 14:00

## Pages

- [Oak Street location](https://example.com/oak)
```

**Oak Street JSON-LD draft.** Put this on the location page after updating its visible hours.

```json
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "@id": "https://example.com/oak#business",
  "name": "Oak Street Furniture Repair",
  "url": "https://example.com/oak",
  "telephone": "+1-555-0100",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "12 Oak Street",
    "addressLocality": "Springfield",
    "addressRegion": "IL",
    "postalCode": "62701",
    "addressCountry": "US"
  },
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": "Thursday",
      "opens": "09:00",
      "closes": "17:00"
    },
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": "Saturday",
      "opens": "10:00",
      "closes": "14:00"
    }
  ]
}
```

Confirm services and the rest of the weekly hours against current business records before adding them to the new files.

**Recheck.** On or after 25 December, repeat the same six questions using the same assistants, search location and sign-in state. Save the answers and citations. Allow about 30 days after the actual fixes before judging whether sources and answers changed.

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-business-profile-mcp&utm_content=example_local_ai_visibility), I could re-read Oak Street’s Thursday hours and compare GA4 visits from assistants over complete periods before and after the fixes.
