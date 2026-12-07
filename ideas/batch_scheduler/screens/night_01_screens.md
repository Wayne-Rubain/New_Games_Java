# Night 1 screens (Claude, 2026-12-05; Wayne: "make the decisions yourself, we can modify later")

Every screen the player sees on Night 1, in the order they meet them. Mock-ups (copies in screens/canvas/) are on the design
canvas, page "Night 1 screens": https://claude.ai/artifact/MqL6nPzfgzEis3uiiiCNfM
All choices below are Claude's; Wayne can change any of them.

## Decisions made for Night 1
- Bank: **Ashford County Bank** (fictional; check no real bank uses the name before release).
  Monday, March 7, 1983. One CPU. 27 jobs (data/night_01_jobs.csv).
- Trainer shown: **Doris M.** (novice trainer: 25 years on the console, patient, a story with every
  tip). Normal and expert trainers keep placeholder names Ken T. and Lyle B.
- Operators: 2nd shift (3-11 PM) **Linda S.** on the console, **Marv K.** on tapes and the printer;
  3rd shift (11 PM-7 AM) **Sal R.** console, **Joyce W.** tapes and printer.
- On call (1983, no DBA yet): **Walt H.** Deposits/Checks, **Lena W.** ACH/Loans, **Al D.** systems
  programmer.
- Look: the truck blend for every board, desk, plan and report; **green screen** for the console
  and the console side of the abend; paper for the ticket, run book, turnover log, printouts.
- Night 1 is turn-like before START BATCH and real-time (pause/1x/2x/4x) after, like the truck game.

## The scripted abend
- **PDDAD020 (the sort) abends SB37 at about 10:24 PM**: out of space on the sorted output file.
  Transit sent a heavier Monday than usual, so the output outgrew its space.
- It's on the critical path (posting waits on it), but it's safe: the sort only reads and writes
  work files, so a rerun from the top can't hurt anything.
- The run book (page PDDAD020) says: operator may restart with the larger space allocation
  (the "BIG" option) without paging; page Deposits on-call only if it fails a second time.
- **Doris walks the player through it in 4 steps**, and the game waits for each:
  1. Read the console message (she points at it).
  2. Open the ticket and the run book page.
  3. Decide: fix it yourself (the run book allows it) or page Walt H. Paging works too, but Walt
     answers in ~10 minutes, says "the run book covers that," and it costs a call-out.
  4. Restart PDDAD020 with BIG space, then watch it finish. She explains why a sort is safe to rerun
     and a posting job is not ("never PDDAD030 from the top without the restore").
- Mock-up timeline: abend 10:24 PM, restarted 10:29 PM, PDDAD020 ends ~11:08 PM, so posting starts
  after the 11:00 PM shift change and Sal R. inherits it (Linda's turnover log warns him).
- Scoring on Night 1: the abend can't cost more than a few points; the lesson is the point.
  Fixed per the run book in under 15 minutes = a GOOD CALL bonus on the morning report.

## Screen list

| # | Screen | Look | When | What the player does |
|---|---|---|---|---|
| 00 | Year card: 1983 | Blend, newspaper clipping | First launch, before the desk | Reads (skippable): the shop in 1983, a world headline or two, what's new |
| 01 | Pre-batch desk | Blend | 6:30-7:00 PM, game time per task | Picks tasks within 30 game minutes: Doris's memo, turnover log from day shift, call Transit, check the ACH tape, on-call roster, In box |
| 02 | Tonight's work | Blend | Planning (clock stopped) | Sees the 5 streams, their jobs, deadlines and risk flags |
| 03 | Resources | Blend | Planning | Sees initiators, tape drives, printer + forms, operators by shift |
| 04 | Job network | Blend | Planning | Sees who feeds whom and the critical path; taps a job for its card |
| 05 | Planning: Doris's plan + your choices | Blend | Planning | Night 1's 3 light choices: print order, housekeeping tonight or later, tape staging. Then START BATCH |
| 06 | Console | Green screen + paper | Run phase | Watches queues and the log, answers mounts, opens tickets; speed control |
| 07 | Abend ticket + walkthrough | Paper ticket + run book, Doris steps | 10:24 PM | Follows Doris's 4 steps; restarts PDDAD020 or pages Walt |
| 08 | Shift change | Paper turnover log | 11:00 PM | Reads Linda's handoff notes, meets Sal and Joyce |
| 09 | Print room | Blend | When reports are ready (~midnight on) | Orders the print queue, schedules forms changes |
| 10 | Morning report | Blend + green-bar | 7:00 AM | Grade, deadlines met, what cost you, good calls, Doris's comments, replay |

Not needed on Night 1 (come later): pager/phone screen (Night 1 pages from the ticket), week
on-call schedule, change control, budget, the In box as its own screen (on the desk for now).

## Screen notes

### 00 Year card
- Headline "1983" + 3 short items: the shop (one mainframe, reel tapes, a 600-line-a-minute
  printer), the bank (Ashford County Bank, 31 branches, ATMs new last year), the world (facts to
  verify before release). "Begin your first night" button. Shown once per level.

### 01 Pre-batch desk
- Tasks with game-minute costs (like the truck pre-order desk): Doris's memo 2, day shift's
  turnover log 3, call Transit for an ETA 5, call the Fed courier desk about the ACH tape 5,
  check the on-call roster 2, check the printer forms on hand 3, In box memo 2-5.
- Time-left bar (30 min normal, 45 novice, 20 expert). Results stack on the desk as paper.

### 02 Tonight's work
- One card per stream (Checks, Deposits, ACH, ATM, Loans, GL, Housekeeping): jobs in order,
  average run, deadline, flags (WAITS ON TRANSIT, WAITS ON FED TAPE, DEFERRABLE).

### 03 Resources
- Initiators: A1-A3 disk, T1-T2 tape. Drives 1-4 with what's mounted. Printer with forms loaded
  and forms on hand (plain, statements, notices). Operators by shift with strengths.

### 04 Job network
- Boxes by stream, arrows for "needs", deadlines as end flags, critical path in bold orange.
  Static structure (like the truck map: shows structure, not live status).

### 05 Planning (Night 1 version)
- Doris has already set priorities and holds (shown, locked for the trainee).
- Timeline (bars with readable labels, the 12/5 fix) + deadline slack.
- The 3 choices as simple controls: print order list (drag), housekeeping toggles (REORG tonight?
  dump tonight?), tape staging checklist. Doris's note on each.

### 06 Console (Night 1 version)
- Same layout Wayne picked (green screen + paper). Moment shown: 10:24 PM, SB37 just hit.

### 07 Abend ticket + walkthrough
- Left: the ticket (number, job, step, code in plain words, time, what it feeds, slack).
- Middle: run book page PDDAD020 with the allowed fix highlighted.
- Right: Doris's 4 steps as a checklist, current step highlighted; actions at the bottom.

### 08 Shift change
- Linda's turnover log (handwritten-style notes on a form), what's running, what's next, warnings;
  Sal and Joyce arrive. One button: "Take the console."

### 09 Print room
- Queue of print jobs in order with minutes and forms; forms loaded now; a timeline showing
  when each finishes vs its deadline; drag to reorder; forms change costs ~10 min.

### 10 Morning report
- Grade with buckets (Deadlines 40, Data 20, Cost 15, Smooth 15, Procedures 10; draft weights),
  deadline sheet (green-bar), what cost you (cause chain), good calls, Doris's sticky, buttons for
  replay and next night.
