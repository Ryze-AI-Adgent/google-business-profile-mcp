# LocalBusiness markup: subtypes and a pattern for several locations

Use only facts the owner confirmed and that are visible on the page. Leave out missing optional facts. Confirm required fields before publishing. Google's rules: [LocalBusiness structured data](https://developers.google.com/search/docs/appearance/structured-data/local-business). Types: [schema.org LocalBusiness](https://schema.org/LocalBusiness).

## Pick the most specific subtype

| Business | Type to use | Not |
|---|---|---|
| Restaurant, café | `Restaurant`, `CafeOrCoffeeShop` | generic `LocalBusiness` |
| Dentist, clinic | `Dentist`, `MedicalClinic` | generic `MedicalBusiness` when a closer type fits |
| Lawyer, law firm | `LegalService` | `Attorney` (older type, avoid) |
| Plumber, electrician, roofer | `Plumber`, `Electrician`, `RoofingContractor` | `HomeAndConstructionBusiness` when a closer type fits |
| Car repair | `AutoRepair` | `AutomotiveBusiness` when a closer type fits |
| Estate agent | `RealEstateAgent` | |
| No subtype fits (for example furniture repair) | `LocalBusiness` | an invented type |

If you are not sure a type exists, check the schema.org list above; never invent one.

## One location

Pattern after the LocalBusiness example in schema-builder by Corey Haines (marketingskills, MIT), with `@id`, five-decimal `geo` and opening hours added:

```json
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "@id": "https://example.com/oak#business",
  "name": "Oak Street Furniture Repair",
  "url": "https://example.com/oak",
  "image": "https://example.com/logo.png",
  "telephone": "+1-555-0100",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "12 Oak Street",
    "addressLocality": "Springfield",
    "addressRegion": "IL",
    "postalCode": "62701",
    "addressCountry": "US"
  },
  "geo": { "@type": "GeoCoordinates", "latitude": "[confirm, 5 decimals]", "longitude": "[confirm, 5 decimals]" },
  "openingHoursSpecification": [
    { "@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Friday"], "opens": "08:00", "closes": "17:00" },
    { "@type": "OpeningHoursSpecification", "dayOfWeek": "Thursday", "opens": "09:00", "closes": "17:00" },
    { "@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "10:00", "closes": "14:00" }
  ]
}
```

## Several locations

- The home page carries the organisation once, with its own `@id` (for example `https://example.com/#organization`).
- Each location page carries its own LocalBusiness block with its own `@id` and `"parentOrganization": { "@id": "https://example.com/#organization" }` (`branchOf` is the older property for the same link and still accepted).
- Do not put every location into one block on the home page.

## Do not

- Omit review and rating markup on the business’s own website. [Google’s review snippet rules](https://developers.google.com/search/docs/appearance/structured-data/review-snippet/)
- Mark up facts a visitor cannot see on that page.
- Fill coordinates, postal codes or hours by guessing.
