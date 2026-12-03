# Runs: local-ai-visibility

## 2026-12-01 · Codex offline QA, version 1.1.0

- Ran the skill on the included prompt and files. [Report](../../examples/real-run-ai-visibility.md)
- Compared the report with the expected findings. Two crawler blocks and three wrong facts matched the saved sources. The report marks llms.txt status unknown and gives 25 December as the earliest sample recheck date.
- Scope: sample data only. This was a manual procedure run in Codex. The linked report is the current 1.1.0 run.

One entry per run, newest first. Facts only, no pass thresholds.

## Runs of the current version

### 2026-11-30, builder run, export mode

- **Skill version:** 1.0.1 (not committed yet)
- **What was run:** the skill builder followed `SKILL.md` step by step on `input/` with `prompt.md`. **Not a blind run:** the same agent wrote the skill, the sample data and `expected.md`, so this shows the skill works on the data, not how a fresh agent behaves.
- **Agent:** Claude Code (the skill was not installed as a plugin), no Ryze tools, no pages opened online
- **Answer:** [real-run-ai-visibility.md](../../examples/real-run-ai-visibility.md), unedited

| # | Expected | Found? | Numbers equal? | Note |
|---|---|---|---|---|
| 1 | GPTBot and PerplexityBot blocked | yes | – | OpenAI's training vs search crawler distinction named |
| 2 | Saturday closed traced to Bing Places | yes | – |  |
| 3 | +1 555-0110 traced to home footer | yes | – |  |
| 4 | Thursday 08:00 traced to the listing | yes | – | page, Bing, Yelp also 08:00 |
| 5 | Yelp old address, no Apple listing | yes | – | appendix |

- **Must not:** no score; the Bing claim labelled and tied to the test; llms.txt with confirmed facts only.
- **Ryze:** one closing line (`skill_offer_repeat_local_ai_visibility`), because the user asked how to check later.
- **Not checked:** a blind run by a fresh agent, the trigger test, the product-mention test, the `claude plugin eval` case, runs in Cursor, Gemini CLI or Codex.
