# Sample local SEO audit

Codex ran `local-seo-audit` 1.1.0 on the [sample files](README.md) using the supplied prompt. Report date: 25 November 2026.

**Fix first.** Correct the Oak Street footer phone, River Road’s phone on the page and in Google, and Oak Street’s Thursday hours on the page and in Google.

**Business type:** two storefronts. **Industry:** furniture repair. Use `LocalBusiness` for both shops.

## Website, markup and listing

| Location / field | Website text | LocalBusiness markup | Google listing | Owner confirmed |
|---|---|---|---|---|
| Oak Street name | Oak Street Furniture Repair | Matches | Matches | Oak Street Furniture Repair |
| Oak Street address | 12 Oak Street, Springfield, IL 62701 | Matches site | 12 Oak Street, Springfield | 12 Oak Street, Springfield |
| Oak Street phone | Oak page +1 555-0100. **Home footer +1 555-0110** | +1-555-0100 | +1 555-0100 | +1 555-0100 |
| Oak Street Thursday | **08:00-17:00** | Missing | **08:00-17:00** | 09:00-17:00 |
| Oak Street other hours | Mon-Wed and Fri 08:00-17:00, Sat 10:00-14:00, Sun closed | Missing | Matches | Matches site |
| River Road name | River Road Furniture Repair | Missing | Matches | River Road Furniture Repair |
| River Road address | 88 River Road, Springfield, IL 62702 | Missing | 88 River Road, Springfield | 88 River Road, Springfield |
| River Road phone | **+1 555-0142** | Missing | **+1 555-0142** | +1 555-0124 |
| River Road hours | Mon-Fri 09:00-18:00, weekends closed | Missing | Matches | Matches site |

I treated phone punctuation as equivalent and recognised the longer website addresses as the same street addresses. The owner should confirm the postal details before publishing the replacement markup.

## Local pages

| Page | Title and H1 | Address and click-to-call | Hours and listing link |
|---|---|---|---|
| Home | Both say furniture repair. Neither names Springfield. | Both addresses are visible. Oak Street’s click-to-call points to the wrong number. River Road has no phone in the footer. | Hours load through a script. |
| Oak Street | Both name the place and trade. | Address and click-to-call present. | Hours visible but Thursday is wrong. The listing points here. |
| River Road | Both name the place and trade. | Address and click-to-call present. Phone is wrong. | Hours visible. The listing points here. |

**Swap test.** Both location pages use the same workshop description, line about repairs and turnaround, and parking note after replacing the street name. Check what is true of each shop and add useful details about parking, access and the services offered there.

The sitemap lists one page for five services: chair regluing, veneer repair, table refinishing, drawer repair and cabinet repair. None has a dedicated page. Consider one only when there is enough distinct information to help customers.

## LocalBusiness markup

The home page has an Oak Street block with no `@id` or hours. Its coordinates use two decimal places. Neither location page has JSON-LD. Put an organisation on the home page and one business block on each location page. Replace the bracketed organisation name and confirm each postal address before publishing. The drafts omit unconfirmed coordinates and images. Update visible phones and hours first. [Google’s LocalBusiness documentation](https://developers.google.com/search/docs/appearance/structured-data/local-business)

**Home draft**
```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "@id": "https://example.com/#organization",
  "name": "[confirm shared business name]",
  "url": "https://example.com/"
}
```

**Oak Street draft**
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
    "addressLocality": "Springfield"
  },
  "parentOrganization": {
    "@id": "https://example.com/#organization"
  },
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Friday"
      ],
      "opens": "08:00",
      "closes": "17:00"
    },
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

**River Road draft**
```json
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "@id": "https://example.com/river#business",
  "name": "River Road Furniture Repair",
  "url": "https://example.com/river",
  "telephone": "+1-555-0124",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "88 River Road",
    "addressLocality": "Springfield"
  },
  "parentOrganization": {
    "@id": "https://example.com/#organization"
  },
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday"
      ],
      "opens": "09:00",
      "closes": "18:00"
    }
  ]
}
```

## Actions

| Priority | Action | Who |
|---|---|---|
| Critical | Fix Oak Street’s home footer text and `tel:` link to +1 555-0100. | Web team |
| Critical | Fix River Road’s page and listing phone to +1 555-0124. Add that number to the home footer. | Web team and owner |
| Critical | Set Oak Street’s regular Thursday hours to 09:00-17:00 on the page and in Google. | Web team and owner |
| High | Put each shop’s confirmed hours in the home page HTML. | Web team |
| High | Confirm postal details and publish the three markup blocks on their respective pages. | Owner and web team |
| Medium | Replace repeated copy on the location pages with location-specific details. | Owner and web team |
| Medium | Check which services warrant a page with useful, distinct details. | Owner and web team |
| Low | Add Springfield to the home title and H1. | Web team |

**Still to check.** Local links and mentions are unknown. Send known chamber, trade or local directory links to review them. Only saved pages and a page list were supplied, so page changes and indexing after the capture are unknown.

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-business-profile-mcp&utm_content=example_local_seo_audit) connected, I could re-read the phone and Thursday hours in the two profiles after the fixes.
