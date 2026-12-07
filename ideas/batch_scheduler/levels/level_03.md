# Level 1, Night 3: Wednesday, payroll night (Claude draft 2026-12-06)

Claude's decisions (Wayne: "you have full permission to create it"). Numbers are placeholders
until a simulator checks them. Job list: data/night_03_jobs.csv. Mock-ups: canvas page "Night 3 screens".

## What Night 3 teaches
1. **Holds are yours now.** Nothing on the job list says PACHD030 has to wait for the Ashford Mills
   payroll tape. The player has to read the In box, see it, and put the hold on themselves.
2. **A hold needs a cutoff.** The Fed courier leaves at 1:30 AM and won't wait. If the payroll tape
   is very late, the player has to let the outbound ACH go without it.
3. **Equipment fails, not just jobs.** The printer jams during the branch reports.
4. **No safety net on reruns.** From tonight on, Doris doesn't stop a rerun from the top.

## What changes from Night 2
| | Night 2 | Night 3 |
|---|---|---|
| Night | Tuesday, March 8, 1983 | Wednesday, March 9, 1983 |
| Priorities | Player | Player |
| Holds | Doris's, locked | **Player sets them** (Doris's shown as suggestions; she doesn't know about the payroll) |
| Doris | 3 hints, stops one rerun | 3 hints, **no more stops** |
| Fed ACH tape | Fog, ~10:45 PM | On time, ~9:00 PM |
| Transit | ~9:20 PM | ~9:25 PM |
| New input | - | **Ashford Mills payroll tape**, by their courier, ~11:30 PM (11:00 PM to 1:15 AM) |
| New job | - | **PACHD025** reads the payroll tape (tape, 10 min) |
| Statements | Tuesday cycle | Wednesday cycle: run 55, print 80 |
| Trouble | S0C7 in posting | **Printer jam** ~1:40 AM (20 min lost) |

## The Ashford Mills payroll
- Ashford Mills is the county's biggest employer (fictional). 1,400 workers get paid Friday by
  direct deposit. The payroll has to go out on Wednesday night's ACH tape to settle on Friday
  (1983 ACH needed up to two days; see research_2026-12-05_bank_batch.md).
- The payroll arrives on tape, by Ashford Mills' own courier, about 11:30 PM.
- **The trap:** PACHD030 (build outbound ACH) only needs PDDAD015 on the job list, so on its own it runs
  at ~7:25 PM, PACHD040 writes the tape, and the payroll is never on it. Friday, 1,400 people aren't paid.
- **How the player learns it:** the In box has a memo from Commercial Services: "Ashford Mills
  payroll tonight, as every Wednesday. Their courier is usually here by 11:30." The desk also has
  a phone call option, "Call Ashford Mills' data processing" (5 min): "Tape leaves here 11 sharp."
- **The right play:** hold PACHD030 until PACHD025 is done, with a **cutoff at about 1:00 AM**. If the
  tape isn't in by then, release the hold and send the outbound without the payroll (the bank then
  calls Ashford Mills first thing, and the payroll goes out Thursday night for a Monday payday).
- **The cutoff math:** PACHD025 10 min + PACHD030 15 + PACHD040 15 + mounts ~5 = ~45 min. The Fed courier
  leaves at 1:30 AM, so the latest safe release is about 12:45 AM. Doris's hint, if asked: "Count
  back from the courier, hon."

## Outcomes for the payroll
| What happened | Score | What the player hears |
|---|---|---|
| Hold set, tape on time, payroll on the outbound tape | Good call +3 | Morning report: "1,400 people get paid Friday." |
| Hold set, tape very late, released at the cutoff, outbound made the courier | Good call +2 | Ops manager: "Right call. I'll phone their controller." |
| Hold set with no cutoff, waited, outbound missed the 1:30 courier | Big Deadlines hit | Every ACH customer is a day late, not only Ashford Mills. VP call. |
| No hold: outbound went at 7:55 PM without the payroll | Big Deadlines hit + Procedures | Thursday 8 AM call from Ashford Mills' controller. |

Tape arrival odds (Claude, to tune): 70% by 11:45 PM, 20% 11:45 to 12:45, 10% after 12:45 (cutoff case).

## The printer jam
- About 1:40 AM, during the branch reports, the paper jams. Joyce W. clears it in about 15 minutes
  and the last ~5 minutes of pages are reprinted: about 20 minutes lost.
- The console shows "PRINTER NOT READY" and the print room screen marks the jam.
- The player's choice: nothing to fix, but the print order now matters. Branch reports must still
  make 5:00 AM; trial balance and notices can slide; statements last.
- Night 3 jam is scripted. From Night 5 on, jams are random (more likely with old ribbons and
  multi-part forms).

## Average Night 3 with good play (hand-checked)
| Time | What |
|---|---|
| 7:00-7:55 PM | PDDAD005, PDDAD010/015, PLNSD010/020 (PACHD030 on hold) |
| 9:00-9:35 PM | Fed tape: PACHD010, PACHD020 |
| 9:25-10:00 PM | Transit releases: PCHKD010, PCHKD020 |
| 10:00-10:40 PM | PDDAD020 sort |
| 10:40 PM-12:10 AM | PDDAD030 posting |
| 11:00 PM | Shift change (Linda S. and Marv K. to Sal R. and Joyce W.) |
| 11:30-11:40 PM | Payroll tape: PACHD025 |
| 11:40 PM-12:10 AM | PACHD030, PACHD040: outbound ACH with the payroll |
| 12:10-12:40 AM | PDDAD040 interest, PATMD010/020, PDDAD050 overdraft list |
| 12:40-1:35 AM | PDDAD060 branch reports, PDDAD090, PDDAD080, GL |
| 12:55-2:25 AM | Printing branch reports, with the jam at ~1:40 (done ~2:25) |
| 1:35-2:50 AM | PHKPD020 reorg |
| 6:00 AM | Onlines up |

Margins with good play: Fed courier +1:20, ATMs ~+4:50, branch reports ~+2:35, onlines ~+3:10,
trial balance ~+4:00, statements ~+3:00.

## Carry-over
- Weekly pack dump: if not run Monday or Tuesday, it's still owed (2 nights left). The In box memo
  from the ops manager gets shorter each night.
- Reorg: skipped 3 nights and PDDAD030 runs 10% slower from tonight.
- Statement forms: if never ordered, 1 box left and Wednesday's cycle uses about 1 box. Thursday
  would run out (a Night 4 problem).

## Screens for Night 3
Reused: desk, tonight's work, resources, job network, planning (priorities), console, pager,
restart, shift change, print room, morning report.
New (mock-ups on the canvas, page "Night 3 screens"):
1. **Hold editor**: pick a job, hold it until an event (a tape, a job, a time), set a cutoff and
   what happens at the cutoff (release / ask me / keep holding).
2. **Cutoff decision**: 12:45 AM, the payroll tape isn't here. Release now or wait.
3. **Printer jam**: the print room with the jam marked and the finish times pushed back.

## Claude decisions Wayne can change
- The payroll customer is Ashford Mills (fictional, same county as the bank).
- The cutoff has three settings: release automatically, ask me (pauses the game), keep holding.
  Night 3 defaults to "ask me" so the player sees the decision once.
- The jam is the only trouble on Night 3. No abend tonight: the hold is the lesson.
