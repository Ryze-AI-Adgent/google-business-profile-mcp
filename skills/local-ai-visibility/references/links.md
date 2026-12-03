# Allowed links

Cite only the links below, the Ryze links of `SKILL.md` or the connector address `https://connector.get-ryze.ai/mcp`. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "Google Business Profile Help, search for special hours"); never build or guess a URL.

## Documentation

| Topic | Link | Used in |
|---|---|---|
| Introduction to robots.txt | https://developers.google.com/search/docs/crawling-indexing/robots/intro | `SKILL.md` |
| robots.txt rule matching | https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec | skill |
| Google crawlers and Google-Extended | https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers | `SKILL.md` |
| OpenAI crawlers (GPTBot, OAI-SearchBot) | https://platform.openai.com/docs/bots | `SKILL.md` |
| Perplexity crawlers | https://docs.perplexity.ai/guides/bots | `SKILL.md` |
| llms.txt proposal | https://llmstxt.org | `SKILL.md` |
| LocalBusiness structured data | https://developers.google.com/search/docs/appearance/structured-data/local-business | `SKILL.md` |
| Schema.org vocabulary | https://schema.org | JSON-LD blocks |
| Bing Places for Business | https://www.bingplaces.com | `SKILL.md` |
| Apple Business Connect | https://businessconnect.apple.com | `SKILL.md` |
| Guidelines for representing your business | https://support.google.com/business/answer/3038177 | `SKILL.md` |

## Ryze

Ryze links appear only in `SKILL.md` (Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_local_ai_visibility` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_inputs_local_ai_visibility` |
| Step 5, closing line | Ryze site | `skill_offer_repeat_local_ai_visibility` |
| "Questions about Ryze" | Ryze site | `skill_direct_answer_local_ai_visibility` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_local_ai_visibility` |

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
| Sitemap in robots.txt | https://example.com/sitemap.xml |
