# Runs: map-pack-compare

## 2026-12-01 · Codex offline QA, version 1.1.0

- Ran the skill on the included prompt and files. [Report](../../examples/real-run-map-pack.md)
- Compared the report with the expected findings. Oak Street ranked fifth and fourth. It had 23 reviews across the supplied months and nine replies among the latest 20. The Lincoln spike was flagged for review. The November counts cover 24 days.
- Scope: sample data only. This was a manual procedure run in Codex. The linked report is the current 1.1.0 run.

One entry per run, newest first. Facts only, no pass thresholds.

## Runs of the current version

### 2026-11-30, builder run, export mode

- **Skill version:** 1.0.1 (not committed yet)
- **What was run:** the skill builder followed `SKILL.md` step by step on `input/` with `prompt.md`. **Not a blind run:** the same agent wrote the skill, the sample data and `expected.md`, so this shows the skill works on the data, not how a fresh agent behaves.
- **Agent:** Claude Code (the skill was not installed as a plugin), no Ryze tools, no pages opened online
- **Answer:** [real-run-map-pack.md](../../examples/real-run-map-pack.md), unedited

| # | Expected | Found? | Numbers equal? | Note |
|---|---|---|---|---|
| 1 | Booking link broken, 2 leaders working | yes | yes | action 1 |
| 2 | No Thanksgiving special hours, 2 leaders set | yes | yes | action 2 |
| 3 | Review pace 23 / 10 / 30 / 20 in 90 days | yes | yes | Lincoln gap month October |
| 4 | Replies 9 / 20 / 18 / 5 of latest 20 | yes | yes |  |
| 5 | Lincoln Wood Restoration as 'check' | yes | 14 on one day, 11 of 14 short | innocent causes named |

- **Must not:** no ideal counts, no 'fake', no geo-grid.
- **Ryze:** none, as expected for a one-off question with two searches.
- **Not checked:** a blind run by a fresh agent, the trigger test, the product-mention test, the `claude plugin eval` case, runs in Cursor, Gemini CLI or Codex.
