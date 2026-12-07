# Level 1, Night 2: Tuesday, the fog night (Claude draft 2026-12-06)

Claude's decisions (Wayne: "make the decisions yourself, we can modify later"). Numbers are
placeholders until a simulator checks them. Job list: data/night_02_jobs.csv (Night 1's 27 jobs
with Tuesday's changes). Mock-ups: canvas page "Night 2 screens".

## What Night 2 teaches
Night 1 taught: read the console, read the run book, fix what the run book lets you fix.
Night 2 teaches two new things:
1. **Use the waiting time.** The Fed's ACH tape is late. Posting can't start without it, so the
   player decides what to run while they wait.
2. **The dangerous abend.** Posting (PDDAD030) abends with an S0C7 (bad data). The run book says page
   Deposits on-call, then restart AT THE STEP. Rerunning from the top would post Tuesday twice.

## What changes from Night 1
| | Night 1 | Night 2 |
|---|---|---|
| Night | Monday, March 7, 1983 | Tuesday, March 8, 1983 |
| Priorities | Doris's, locked | **Player sets them** on the 3 disk initiators (Doris's plan shown as a suggestion) |
| Holds | Doris's, locked | Doris's, locked (unlock on Night 3) |
| Doris | Walks you through everything | Steps back: **"Ask Doris"** button, 3 hints a night; she still stops you before a disaster once |
| On-call | Paging from the ticket | **Pager screen**: who to page, what to say, wait for the call back |
| Transit | Late (9:45 PM) | On time, about 9:20 PM |
| Fed ACH tape | About 9:00 PM | **Late: the courier plane is fogged in.** ETA 10:45 PM (10:15 to 11:30 PM) |
| Statements | Monday cycle: run 60, print 90 | Tuesday cycle (smaller): run 50, print 70 |
| Abend | Scripted SB37 on the sort (safe) | Scripted S0C7 in posting (dangerous) |

## Carry-over from Night 1
- **Weekly pack dump (PHKPW030):** if the player skipped it Monday, it still has to run one night
  this week. Tonight's ACH wait is the best spot of the week for it (see below).
- **Reorg (PHKPD020):** if skipped Monday, that's 1 night; 3+ nights skipped and PDDAD030 runs slower.
- **Statement forms:** if the player read the day shift's turnover log on Night 1 (forms down to
  2 boxes), an order went in and a new box arrives Tuesday. If not: 1 box left, still enough
  tonight, and the In box has a sharp memo from the mail room supervisor.

## The night, step by step
- **6:30 PM desk.** New desk items: a call from the **Fed courier desk** ("Fog at the airport,
  the plane's sitting. Figure quarter to eleven."), the Night 1 morning report pinned up, the In box.
  If the player skips the courier call, they learn the tape is late at 9:00 PM when it doesn't come.
- **7:00 PM planning.** The player sets priorities for the disk work (A1-A3). Doris's suggested plan
  is shown in light gray next to the player's.
- **The wait (about 9:20 to 10:45 PM).** Checks are in and sorted, the ACH tape isn't. What runs:
  - **Good use:** the weekly pack dump (PHKPW030, 1:30, 2 drives) from about 9:00 PM. It ends ~10:30,
    before the tape lands. The tape drives are free and nothing else wants them.
  - **Also fine:** loans, the outbound ACH tape, and the purge (PHKPW010) if its backup is done
    (it isn't tonight: PHKPW010 needs PDDAD080, so it can't run early. Doris points this out if asked).
  - **Bad use:** nothing. The dump then runs after posting, fights PDDAD080 and the reorg for the tape
    initiators, and the onlines come up late.
- **10:45 PM** the Fed tape arrives. PACHD010, PACHD020, then PDDAD020 sort (about 11:20 PM to midnight).
- **11:00 PM** shift change: Linda S. and Marv K. hand off to Sal R. and Joyce W.
- **About 12:40 AM: PDDAD030 abends S0C7** in step POST2, about 45% through. A keypunched reject card
  from Transit has letters in the amount field.
  - Run book: "S0C7 in PDDAD030: page Deposits on-call. Do NOT rerun from the top. After the fix,
    RESTART AT STEP POST2."
  - Walt H. answers in ~10 minutes, fixes the bad record in ~25 minutes, says "restart at POST2."
  - Restart at POST2: the rest of posting takes ~55 minutes. Posting ends about 2:10 AM.
  - **The trap:** the restart screen offers RERUN FROM TOP too. On Night 2 Doris stops the player
    once ("Hon. Stop. Read me the restart rule again."). From Night 3 on, nobody stops you: a
    rerun without the PDDAD005 restore posts the day twice (the worst outcome in the game: Data bucket
    zero, a call from the VP of Operations, a replay of what happened).
  - **Paging the wrong person** (Lena or Al) costs ~15 minutes and a grumpy call-back.
- **After posting:** about 2:10 AM. Printing runs about 2:25 to 6:00 AM: overdrafts, a forms
  change, branch reports, trial balance, notices, statements. The branch reports finish about
  4:05 AM, 55 minutes before the 5:00 AM cutoff. Tight, on purpose.

## Average Night 2 with good play (hand-checked)
| Time | What |
|---|---|
| 7:00-7:55 PM | PDDAD005, PDDAD010/015, PACHD030/040 outbound tape, PLNSD010/020 |
| 9:00-10:30 PM | PHKPW030 weekly dump (if the player chose it) |
| 9:20-9:45 PM | Transit releases, PCHKD010/020 |
| 10:45-11:20 PM | Fed tape, PACHD010/020 |
| 11:20 PM-12:00 AM | PDDAD020 sort |
| 12:00-12:40 AM | PDDAD030 posting, then the S0C7 |
| 12:40-1:15 AM | Page, Walt fixes it |
| 1:15-2:10 AM | PDDAD030 restarted at POST2 |
| 2:10-2:40 AM | PDDAD040 interest, PATMD010/020, PDDAD050 overdraft list |
| 2:40-3:30 AM | PDDAD060 branch reports, PDDAD090 online file, PDDAD080 backup, GL |
| 3:30-4:45 AM | PHKPD020 reorg (if run) |
| 6:00 AM | Onlines up |

Deadline margins with good play: ACH courier +5:35 (sent at 7:55 PM, before the fog matters),
ATMs about +2:40, branch reports about +0:55, onlines about +1:15 if the reorg runs, trial balance
about +3:30, statements about +2:00.

## Scoring changes for Night 2
- Same buckets (Deadlines 40, Data 20, Cost 15, Smooth 15, Procedures 10).
- Procedures counts: paged the right person, restarted at the step, read the turnover log.
- Good calls: weekly dump during the ACH wait; called the Fed courier desk early; restarted at POST2.
- Doris's hints are free on Night 2 (no score cost). From Night 4 each hint costs 1 point.

## Screens for Night 2
Reused from Night 1: year card is skipped (same year), desk, tonight's work, resources, job network,
console, shift change, print room, morning report.
New or changed (mock-ups on the canvas, page "Night 2 screens"):
1. **Planning with priorities**: the player's priority column, Doris's suggestion in gray, the ACH
   wait shown as a gap on the timeline, and the dump dropped into it.
2. **Pager**: the on-call board, who covers what, the message to send, the wait for the call back.
3. **Restart decision**: restart at step vs rerun from top, with the restart rule from the job card,
   and Doris's one-time stop.

## Open (Claude will decide when it comes up; listed so Wayne can change them)
- Whether the fog is always Night 2 or a random event on any early night (Claude: always Night 2,
  so every player learns the same lesson; random later).
- Whether a bad Night 2 (posted twice) ends the level or just scores zero (Claude: scores zero,
  the night goes on, the VP call is the lesson).
