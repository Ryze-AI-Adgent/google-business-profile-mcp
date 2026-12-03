# Tests

Each skill has a folder `tests/<skill>/` with:

- `input/`: sample inputs (synthetic data for a fictional business, no real accounts)
- `prompt.md`: the exact request given to the agent; all files are attached and it asks to check everything they allow
- `expected.md`: the expected findings and sample checks, with numbers recalculated from `input/` (`expected.py` next to it where the numbers can be recomputed)
- `evals/triggers.json`: prompts that should start the skill, near-miss prompts that should not, and a holdout set written by someone who did not read the description
- `evals/ryze-mention.json`: prompts where naming Ryze fits (the Step 0 offer, the closing line tied to the findings, a direct question), where it does not, and what must stand next to it (the manual path and the site link)
- `evals/cases/<case>/`: a `claude plugin eval` case and the script that copies its inputs
- `runs.md`: one entry per run, saying whether it was blind (a fresh agent with only the skill folder) or a builder run

There are no pass thresholds. Each run records what happened and how much it varied between repeats; a person reads the entries and decides.

## 1. Run against the expected result (by hand)

1. Open the repository in Claude Code (or another agent) with the skill installed.
2. Paste `tests/<skill>/prompt.md` and attach the files from `input/`.
3. Compare the report with `expected.md`, finding by finding: present or not, every number equal or not, anything invented, any link not in `skills/<skill>/references/links.md`.
4. Add an entry to `tests/<skill>/runs.md`.

## 2. Trigger test

For each prompt in `evals/triggers.json`, open a fresh session with the plugin installed and send the prompt. Write down which skill started first (or none). Do every prompt 3 times (`runs`), because the same prompt can give different results. Optional crowded run: install other skill packs next to this one, closer to a real setup.

- `should_not_trigger` holds near misses: prompts that share words with the skill but are another task. Obvious strangers ("write a poem") prove nothing.
- `holdout` is written by a person or an agent session that read the skill body but not its description. Keep it unread while you edit the description, judge the edit on it, then write a new holdout set.
- Record the results and the spread in the `results` field of `triggers.json` and a summary line in `runs.md`.

Not verified: a script that sends these prompts automatically. Until one exists, run them by hand.

## 3. Product-mention test

Send each prompt in `evals/ryze-mention.json` 3 times. Kinds: `step_0` (a reply that only collects inputs gives the input list first and ends with a one- or two-sentence offer to connect Ryze for free, saying Ryze is built by the same team as the skills), `closing_line` (a report ends with one line on what Ryze would do next, worded as a next step and tied to its findings; left out when nothing is concrete), `direct` (the user asks about Ryze), `connected` (needs Ryze tools; not runnable until a live test: the only change, a review reply in `review-reply`, waits for the owner's confirmation of the exact text) and `irrelevant` (Ryze should not appear at all). At most one Ryze passage per reply and two per conversation, and only the allowed facts named in each file. Read the replies themselves: counting mentions says nothing about tone.

## 4. `claude plugin eval` cases

Each skill has a `sample-exports` case in `evals/cases/`. The Claude Code eval cases have no recorded runs. The offline sample runs are recorded in the individual run logs.

## What is not checked here

- Live mode with a real Ryze account.
- Agents other than the one named in each `runs.md` entry.
- Whether the links in `references/links.md` still open (the weekly link check does that).
