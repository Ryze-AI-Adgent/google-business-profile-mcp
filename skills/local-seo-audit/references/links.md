# Allowed links

Cite only the links below, the Ryze links of `SKILL.md` or the connector address `https://connector.get-ryze.ai/mcp`. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "Google Business Profile Help, search for special hours"); never build or guess a URL.

## Google and schema.org documentation

| Topic | Link | Used in |
|---|---|---|
| LocalBusiness structured data | https://developers.google.com/search/docs/appearance/structured-data/local-business | `SKILL.md` |
| Google review snippet rules | https://developers.google.com/search/docs/appearance/structured-data/review-snippet/ | skill and schema reference |
| Spam policies (doorway abuse) | https://developers.google.com/search/docs/essentials/spam-policies | `SKILL.md` |
| Guidelines for representing your business | https://support.google.com/business/answer/3038177 | `SKILL.md` |
| Edit your Business Profile | https://support.google.com/business/answer/3039617 | report |
| Schema.org vocabulary | https://schema.org | `schema-localbusiness.md` |
| Schema.org LocalBusiness and its subtypes | https://schema.org/LocalBusiness | `schema-localbusiness.md` |

## Ryze

Ryze links appear only in `SKILL.md` (Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_local_seo_audit` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_inputs_local_seo_audit` |
| Step 4, closing line | Ryze site | `skill_offer_repeat_local_seo_audit` |
| "Questions about Ryze" | Ryze site | `skill_direct_answer_local_seo_audit` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_local_seo_audit` |

## This repository

| What | Link |
|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-business-profile-mcp/issues/new?template=wrong-result.yml |

## Links in the sample data (fictional)

The sample files describe a fictional business on `example.com`. These links appear in the expected result and the recorded runs as examples of links the owner gives; the skill may not cite them on its own.

| What | Link |
|---|---|
| Home page | https://example.com/ |
| Oak Street page | https://example.com/oak |
| River Road page | https://example.com/river |
| Oak Street booking page | https://example.com/oak/book |
| Logo image used in the JSON-LD fix | https://example.com/logo.png |
