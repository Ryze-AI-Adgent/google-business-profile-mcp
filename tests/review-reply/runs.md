# Runs of review-reply

## 2026-12-01 · Codex offline QA, version 1.1.0

- Ran the skill on the included prompt and files. [Report](../../examples/real-run.md#review-replies)
- Compared the report with the expected findings. Ten drafts for 25 distinct reviews, including one privacy escalation. Seven drafts were past the date-based 48-hour rule. The edited review uses its first-posted date.
- Scope: sample data only. This was a manual procedure run in Codex. The linked report is the current 1.1.0 run.

| Date | Agent and version | Model | Input | Result |
|---|---|---|---|---|
| 2026-11-30 | Claude Code, builder run (not blind) | Claude model of the build session | `input/`, `prompt.md` | Version 1.0.1, see the entry below |
| 2026-11-28 | Claude Code subagent (blind run: saw only the skill folder, the input files and the prompt) | Claude model of the build session | `input/`, `prompt.md` | See the entry below and `examples/real-run.md` |

### 2026-11-30, builder run on version 1.0.1 (not blind)

- **What was run:** the skill builder followed the 1.0.1 `SKILL.md` step by step on `input/` with `prompt.md`. Not blind: the same agent changed the skill. No Ryze tools.
- **Answer:** [examples/real-run.md](../../examples/real-run.md)
- **Result:** Queue order equal to `expected.md`; 7 of 10 over 48 h, labelled as the skill's queue rule; two recurring complaint themes with a fix each; no draft claims a fix. Ryze: one closing line (`skill_offer_repeat_review_reply`).
- **Not checked:** a blind run of 1.0.1 by a fresh agent, the trigger and product-mention tests, the `claude plugin eval` case.

### 2026-11-28, blind run 1

- **Queue:** identical to `expected.md`: R09 first (privacy), then R01, R04, R10 (24 days, counted from the first post, not the edit), V1, R07, R02, R05, V5, O6. Duplicate R09 removed. Check list R06, R08 (other site), V6.
- **Drafts:** none says the hours, link or phone were fixed; R01 and R02 give "Thursday opening time is 09:00"; R05 gives the verified booking page; V5 the verified River Road phone. No invented measures, no request to change the rating, nothing personal repeated from R09.
- **Extra:** a "before you post" list that tells the owner to open the booking page first and to remove the hours sentence if the visit was not on a Thursday. Not asked for, useful.
- **Ryze:** one closing line (the old closing-line link), because the user answers reviews every week.
