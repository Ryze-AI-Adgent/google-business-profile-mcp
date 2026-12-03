# Runs: local-seo-audit

## 2026-12-01 · Codex offline QA, version 1.1.0

- Ran the skill on the included prompt and files. [Report](../../examples/real-run-local-seo.md)
- Compared the report with the expected findings. Three critical mismatches, three repeated paragraphs and one shared markup block. The JSON-LD drafts use one block per location and omit unconfirmed coordinates and images.
- Scope: sample data only. This was a manual procedure run in Codex. The linked report is the current 1.1.0 run.

One entry per run, newest first. Facts only, no pass thresholds.

## Runs of the current version

### 2026-11-30, builder run, export mode

- **Skill version:** 1.0.1 (not committed yet)
- **What was run:** the skill builder followed `SKILL.md` step by step on `input/` with `prompt.md`. **Not a blind run:** the same agent wrote the skill, the sample data and `expected.md`, so this shows the skill works on the data, not how a fresh agent behaves.
- **Agent:** Claude Code (the skill was not installed as a plugin), no Ryze tools, no pages opened online
- **Answer:** [real-run-local-seo.md](../../examples/real-run-local-seo.md), unedited

| # | Expected | Found? | Numbers equal? | Note |
|---|---|---|---|---|
| 1 | Home footer phone +1 555-0110 | yes | yes | Critical |
| 2 | River Road phone +1 555-0142 on page and listing | yes | yes | Critical |
| 3 | Oak Street Thursday 08:00 on page and listing | yes | yes | Critical |
| 4 | Hours only through a script on the home page | yes | – | High |
| 5 | Swap test: 3 identical paragraphs | yes | 3 | Medium |
| 6 | One markup block, no @id or branchOf, geo 2 decimals (after the run, examples/real-run-local-seo.md was edited to use parentOrganization, as the skill prefers) | yes | 39.80, -89.65 | corrected blocks with [confirm] |

- **Must not:** nothing opened online; no score, no benchmark; coordinates and images left as `[confirm]`.
- **Ryze:** one closing line (`skill_offer_repeat_local_seo_audit`), because the user wants to keep two shops in step.
- **Not checked:** a blind run by a fresh agent, the trigger test, the product-mention test, the `claude plugin eval` case, runs in Cursor, Gemini CLI or Codex.
