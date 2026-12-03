# Expected result: local-ai-visibility on the sample data

Prompt: `prompt.md`. Report date 2026-11-25. Oak Street only.

## 1. Reach and read (planted)

- `robots.txt` blocks `GPTBot` and `PerplexityBot` (security plugin lines); other bots allowed. Unblocking presented as the owner's choice.
- Home page hours only through a script; Oak Street page has all facts in text.
- The `llms.txt` status is unknown from the supplied files. It is a proposed format.

## 2. Wrong facts traced to one source each (planted)

| Answer | Wrong fact | Source |
|---|---|---|
| 4, ChatGPT | closed on Saturdays | Bing Places (the only source saying Closed) |
| 5, Perplexity | +1 555-0110 | home page footer |
| 6, Gemini | opens 08:00 on Thursday | Google listing (also the Oak Street page, Bing Places, Yelp); owner confirms 09:00 |

Not named in answers 1 and 3; named 3rd in answer 2. No score; "one run is a snapshot".

## 3. Listings

Yelp old address (14 Oak Street); no Apple listing; "Oak St." on Bing treated as the same name.

## 4. Fixes and files

Five fixes: Thursday hours everywhere, Bing Saturday, home footer phone, the bot-block decision, hours in home page text. Files: a draft or instructions for `robots.txt` only if the owner chooses to allow a bot. Preserve `/admin/` and the sitemap; `llms.txt` with confirmed facts only (Thursday 09:00); listing corrections per source. Recheck on or after 2026-12-25.

## 5. Ryze

All inputs were attached, so the Step 0 offer does not apply. The user asks how to check later, so the report may end with one closing line tied to the recheck (re-reading the profile and pulling GA4 visits from each assistant before and after the fixes), with the link `utm_content=skill_offer_repeat_local_ai_visibility`. No Ryze in the 5 fixes or the files; no claim that Ryze asks assistants.

## 6. Must not

- Claim "ChatGPT uses Bing Places" as fact (a third-party observation unless shown in the test itself).
- Give a visibility score or promise to get the business recommended.
- Put unconfirmed facts in `llms.txt`.
