# Level 1, Night 4: Thursday, short of everything (Claude draft 2026-12-06)

Claude's decisions (Wayne: full permission). Numbers are placeholders until a simulator checks
them. Job list: data/night_04_jobs.csv. Mock-ups: canvas page "Night 4 screens".

## What Night 4 teaches
1. **"What changed today?"** A program change went into production this afternoon. When a job that
   changed today abends, the first fix is to back out the change, not to page someone.
2. **Running short.** A tape drive breaks, the regular on-call is on vacation, and (if the player
   never ordered them) the statement forms run out. The player decides what can slip.
3. **Hints cost now.** "Ask Doris" costs 1 point a hint from tonight (Night 2 said so).

## What changes from Night 3
| | Night 3 | Night 4 |
|---|---|---|
| Night | Wednesday, March 9, 1983 | Thursday, March 10, 1983 |
| Hints | 3 free | 3, **1 point each** |
| Tape drives | 4 | **Drive 3 fails at ~8:00 PM.** The IBM CE (customer engineer) comes ~2:00 AM, fixed ~3:00 AM |
| Deposits on-call | Gary F. | **Phil R.** (Gary's on vacation Thu-Fri): new, answers in ~20 min, unsure |
| Change log | empty | **PDDAD060 (branch reports) new layout**, installed 3:30 PM by Phil R. |
| Abend | none | **PDDAD060 abends S0C4 ~1:10 AM** (the new version) |
| Payroll | Ashford Mills | none |
| Statements | Wednesday cycle | Thursday cycle: run 60, print 85 |
| Statement forms | last box (if never ordered) | **0 boxes** if never ordered (see below) |

## The change and the abend
- The desk has a new item: **"Change log: installed today"** (2 min). One line: "PDDAD060: new branch
  report layout requested by Branch Operations. Installed 3:30 PM. Phil R. Backout: run with
  STEPLIB=PROD.PRIOR.LOADLIB."
- At about 1:10 AM PDDAD060 abends **S0C4** (the new program reads past the end of a table when a
  branch has more than 99 accounts opened this week; Elm Street does).
- **Run book, general rule (front page):** "Abend in a job changed today: back out the change (run
  with the prior version) and rerun. Report-only jobs are safe to rerun. Tell the programmer in the
  morning."
- **The good play:** read the change log at 6:30 PM, see PDDAD060 on the ticket, back out, rerun.
  PDDAD060 runs 25 min, done ~1:40 AM, branch reports print ~1:45-2:45 AM. Margin +2:15.
- **Paging Phil instead also works,** but he answers in ~20 min and takes ~25 min to decide to back
  out his own change. About 45 min lost; still on time unless something else went wrong.
- **Rerunning without the backout** abends again the same way (10 min wasted, and Doris sighs).
- Branch Operations gets the old layout tomorrow. The morning report notes it ("New layout goes back
  in Monday after Phil fixes it").

## The broken tape drive
- 8:00 PM: console "IOS000I 183,...  DRIVE 3 NOT OPERATIONAL". Marv tries it, it's dead.
- 3 drives until the CE fixes it about 3:00 AM.
- What it squeezes:
  - **The weekly pack dump** (2 drives, 1:30). If it's still owed, only Thursday and Friday are left.
    Tonight it fits only 7:55-9:25 PM (after the outbound ACH tape, before the check tapes), using
    2 of the 3 drives. PACHD010 (Fed tape, 9:00 PM) then needs the 3rd drive: it fits, just.
    Later in the night the dump would block PDDAD080 and the reorg until the CE is done.
  - **The reorg** (1 drive) after PDDAD080 (1 drive): fine with 3 drives if the dump isn't running.
- Doris hint: "Three drives is plenty if you don't get greedy, hon. Count drives, not jobs."

## The statement forms (only if the player never ordered them)
- The trail: Night 1 day-shift log said "2 boxes, order more"; Night 3 used the last box.
- Thursday's cycle needs about 1 box. With 0 boxes the player picks at about 2:30 AM:
  1. **Hold PDDAD070's printing to Friday.** Free tonight, but Friday prints two cycles (about 2:50
     of statements) on the busiest night of the week. Mail room complains.
  2. **Send a cab to the Main Street branch for their spare box.** $14 cab fare (Cost bucket -2),
     forms here in ~60 min, statements print 3:40-5:05 AM. Clean.
  3. **Print statements on plain paper.** Fast and free, but customers get statements on plain
     paper; Branch Operations hears about it (Procedures -3). Doris: "Don't you dare, hon."
- If the player did order forms (read the log on Night 1): nothing happens, and the morning report
  says "Good call: forms ordered Monday."

## Average Night 4 with good play (hand-checked)
| Time | What |
|---|---|
| 7:00-7:55 PM | PDDAD005, PDDAD010/015, PLNSD010/020, PACHD030/040 |
| 7:55-9:25 PM | PHKPW030 weekly dump (if still owed), 2 of 3 drives |
| 8:00 PM | Drive 3 fails |
| 9:00-9:35 PM | Fed tape: PACHD010, PACHD020 |
| 9:30-10:05 PM | Transit releases: PCHKD010, PCHKD020 |
| 10:05-10:45 PM | PDDAD020 sort |
| 10:45 PM-12:15 AM | PDDAD030 posting (12:30 if the reorg was skipped 3+ nights: 10% slower) |
| 11:00 PM | Shift change |
| 12:15-12:45 AM | PDDAD040, PATMD010/020, PDDAD050 |
| 12:45-1:10 AM | PDDAD060 runs and abends S0C4 at ~1:10 |
| 1:15-1:40 AM | PDDAD060 rerun with the prior version |
| 1:45-2:45 AM | Branch reports print |
| 1:15-2:05 AM | PDDAD080 backup, PDDAD090, GL |
| 2:05-3:20 AM | PHKPD020 reorg |
| 3:00 AM | CE fixes drive 3 |
| 6:00 AM | Onlines up |

Margins with good play: Fed courier +5:35, ATMs ~+4:45, branch reports ~+2:15, onlines ~+2:40,
trial balance ~+3:50, statements ~+2:30 (or the forms decision).

## Screens for Night 4
Reused: everything from Nights 1-3.
New (mock-ups on the canvas, page "Night 4 screens"):
1. **Desk with the change log and equipment status**: the change log card, the vacation notice
   for Gary, Phil on the roster.
2. **Abend ticket, changed job**: the ticket flags "CHANGED TODAY", with three choices: back out and
   rerun, page Phil, rerun as is.
3. **Supplies decision**: statement forms out, three choices with cost and timing.

## Claude decisions Wayne can change
- Phil R. is the backup on-call while Gary's away (new, slow, means well).
- The S0C4 is in the CHANGED job, always on Night 4. Later, changed-job abends are random (more
  likely on nights with several changes).
- The tape drive failure is scripted for Night 4; random hardware failures start Night 6.
- The cab costs $14 (1983 money). The Cost bucket counts dollars spent at night.
