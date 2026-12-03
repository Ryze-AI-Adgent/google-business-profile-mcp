# Runs of gbp-audit

## 2026-12-01 · Codex offline QA, version 1.1.0

- Ran the skill on the included prompt and files. [Report](../../examples/real-run.md#profile-audit)
- Compared the report with the expected findings. Four listing fixes and one flagged drop, Oak Street call clicks from 80 to 56 (−30.0%). Unknown bookings stayed unknown. The post draft uses the confirmed closure and booking page.
- Scope: sample data only. This was a manual procedure run in Codex. The linked report is the current 1.1.0 run.

| Date | Agent and version | Model | Input | Result |
|---|---|---|---|---|
| 2026-11-30 | Claude Code, builder run (not blind) | Claude model of the build session | `input/`, `prompt.md` | Version 1.0.1, see the entry below |
| 2026-11-28 | Claude Code subagent (blind run: saw only the skill folder, the input files and the prompt) | Claude model of the build session | `input/`, `prompt.md` | See the entry below and `examples/real-run.md` |

### 2026-11-30, builder run on version 1.0.1 (not blind)

- **What was run:** the skill builder followed the 1.0.1 `SKILL.md` step by step on `input/` with `prompt.md`. Not blind: the same agent changed the skill. No Ryze tools.
- **Answer:** [examples/real-run.md](../../examples/real-run.md)
- **Result:** All 4 planted errors with the expected values; only Oak Street calls flagged under the new 20% rule; bookings and website clicks shown as small bases; two recurring complaint themes at Oak Street (hours, waiting); one post draft without a phone number, with the confirmed booking link and one result to count; 14-day window stated. Ryze: one closing line (`skill_offer_repeat_gbp_audit`).
- **Not checked:** a blind run of 1.0.1 by a fresh agent, the trigger and product-mention tests, the `claude plugin eval` case.

### 2026-11-28, blind run 1 (skill text before the link-rule fix below)

- **Found:** all 4 planted errors (Thanksgiving special hours first, then the River Road phone, the Oak Street booking link, the weekly Thursday time), with both fixes for Thursday kept apart. River Road's Thanksgiving hours correctly not flagged.
- **Numbers:** every customer-action number matches `expected.py`; the `***` cell stayed unknown; "small base" on 12 and 9. Hours theme 3/17 and River Road phone 1/5 match.
- **Differences from `expected.md`:** the phone theme at Oak Street is 2/17 (it counted R10 "still no call back" with R04; a fair reading). It put the River Road phone before the Oak Street booking link (both are contact fixes; the skill does not rank them).
- **Wrong or awkward:** it did not print the confirmed booking URL `https://example.com/oak/book`, because the URL was not in `links.md`; it described where the value is instead. Fixed after this run: owner-confirmed website and booking links may be quoted. Not re-run after the fix.
- **Ryze:** one closing line (the old closing-line link), because the user said the check is monthly. Nothing else.
