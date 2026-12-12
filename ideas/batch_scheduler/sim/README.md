# Batch night simulator (Claude, 2026-12-12)

One engine (`batchsim.js`) used two ways:
- **Checker:** `node check_nights.js 2000` runs Level 1's five nights, the good play and the bad plays the
  level files make claims about, once at average times and 2,000 times with random run and arrival times.
  It writes `report.md` (tables plus each night's timeline) and prints the differences.
- **Prototype:** the browser "fast night" (`../prototype/index.html`) runs the same engine live.

Files: `batchsim.js` (engine), `nights.js` (the five nights as scenarios, with the level files' hand-checked
numbers), `check_nights.js` (the checker), `report.md` (last run).

What it models: 3 disk and 2 tape initiators, 4 tape drives (drive failures by time), tape mounts, inputs
arriving (Transit, Fed tape, payroll tape), holds with cutoffs, priorities, deferrable jobs, abends with
restart at the step or rerun from the top (double posting detected), one printer with a 10-minute forms
change, print order, printer jams.

## What the first run found (2026-12-12)

The hand-made timelines mostly hold up: 34 of 44 checks are within 15 minutes. The differences:

| Night | Finding | Suggested fix (to decide together) |
|---|---|---|
| 2 | The weekly dump run after posting does **not** make the onlines late. Two tape initiators and four drives are enough room, so the "bad play" costs nothing. | Make the trap real: the reorg needs 2 drives (unload and reload), or PDDAD080 writes two copies. Then a late dump collides. |
| 2 | Good play makes the branch-report courier only **88%** of random nights. | Fine for a "tight on purpose" night if the player can win it back (tap mounts, print order); otherwise trim posting's high time (135 to 120). |
| 2 | Trial balance prints at 4:33A, not 3:30A (+2:27 margin, not +3:30): it queues behind the branch reports. | Update the level file's margin; no game change. |
| 3 | **The payroll cutoff at 12:45A is too late.** At 12:42A three disk jobs take all three disk initiators, so the released PACHD030 can't start until 1:07A and the outbound tape misses the 1:30A courier by 9 min, even with the ACH jobs at top priority. | Cutoff 12:30A, or teach "keep a disk initiator free": hold the statements run (PDDAD070) until the ACH tape is written. That second one is a good lesson for Doris to hint. |
| 4 | Statements finish 48 min earlier than the hand check. | Update the level file's margin. |
| 5 | Posting starts **12:52A**; the level table agrees, but the out-of-balance mock-up (N5_02) says 12:10A and the wait option 12:55A. | Redo the mock-up's three columns from the simulator: call Hal = 12:52A, wait = about 1:32A. |
| 5 | Good play makes the branch reports only **75%** of random nights; waiting and reprinting the print order gets +0:03, not +0:25. | Friday is too tight. Start the Friday Transit call at 11:15P, or let the branch reports print before PDDAD070 runs (they already do), or trim the Friday statement cycle. |
| 5 | Overdraft list margin is +5:53, not +3:50 (it's due 9:00A Saturday). | Update the level file. |

## Next for the simulator
- A "par plan" per night: try every reasonable priority and print order and keep the best, to grade against.
- Random events from the event deck, so whole weeks can be tested for fairness.
