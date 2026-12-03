# Allowed links

Cite only the links below, the Ryze links of `SKILL.md` or the connector address `https://connector.get-ryze.ai/mcp`. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "Google Business Profile Help, search for special hours"); never build or guess a URL.

## Google documentation

| Topic | Link | Used in |
|---|---|---|
| Improve your local ranking | https://support.google.com/business/answer/7091 | `SKILL.md` |
| Guidelines for representing your business | https://support.google.com/business/answer/3038177 | `SKILL.md` |
| Edit regular hours | https://support.google.com/business/answer/15300403 | `SKILL.md` |
| Set special hours | https://support.google.com/business/answer/6303076 | `SKILL.md` |
| Read and reply to reviews | https://support.google.com/business/answer/3474050 | `SKILL.md`, `export-guide.md` |
| Posts (Add update) | https://support.google.com/business/answer/7342169 | `SKILL.md` |
| Performance report download | https://support.google.com/business/answer/9918094 | `export-guide.md` |

## Ryze

Ryze links appear only in `SKILL.md` (Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_gbp_audit` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_inputs_gbp_audit` |
| Step 3, closing line | Ryze site | `skill_offer_repeat_gbp_audit` |
| "Questions about Ryze" | Ryze site | `skill_direct_answer_gbp_audit` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_gbp_audit` |

## This repository

| What | Link |
|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-business-profile-mcp/issues/new?template=wrong-result.yml |

## Links in the sample data (fictional)

The sample files describe a fictional business on `example.com`. These links appear in the expected result and the recorded runs as examples of links the owner gives; the skill may not cite them on its own.

| What | Link |
|---|---|
| Oak Street booking page | https://example.com/oak/book |
