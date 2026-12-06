# Batch Scheduler deep dive (2026-12-05)

Claude's deep dive, done at Wayne's request. Everything here is a SUGGESTION, not approved.
When Wayne approves an item it moves into a topic file tagged
"(Claude suggestion, Wayne approved <date>)". Wayne also pasted background from another AI
chat (audience = mainframe retirees in a Facebook group, platform and accessibility advice);
it is folded in below where it changes something, and marked "(pasted advice)".

## Short version

1. **The niche is empty.** Direct Steam and itch.io searches for mainframe, batch, sysadmin and
   data center found no game about a night batch cycle. The nearest things are a 12-level
   marketing mini-game from a scheduler vendor, an incident-diagnosis browser game, and
   data-center hardware sims. Nobody has the people, the uncertainty, or the era.
2. **Build it the same way as the truck game.** The two games have the same bones: a
   pre-shift desk, a plan with the clock stopped, a run phase at 1x/2x/4x, a report and
   replay, weekly reviews, a career ladder, a trainer who fades out, named characters with
   memory, and a par plan to grade against. About half the code can be shared (see Part 7).
3. **Objective: get the night's work done by its deadlines without damaging the data.**
   Deadlines (ACH file out, ATMs refreshed, onlines up at 6 AM, reports on the courier)
   are the "delivery windows". Data integrity (never post a day twice) is the new thing the
   truck game doesn't have, and it makes restart decisions real.
4. **The player doesn't drag every job onto a timeline.** Real production control sets
   priorities, hold times, resource limits and coverage, then reacts. That's also what keeps
   the game from going stale at 2,000 jobs: the player moves from handling jobs to setting
   rules, the same way truck decisions flow down at higher levels.
5. **Same UI framework, its own look.** Reuse Godot + C#, the board/timeline/In box/report
   components and the blend style rules, but skin it as "3270 green screen + paper run book".
6. **Career = a timeline from about 1983 to 1999.** New technology arrives as you climb
   (cartridge tapes, DB2, the tape robot, a scheduler product, sysplex). The final exam is the
   Y2K rollover night.

---

## Part 1. What already exists (searched 2026-12-05)

| Game | What it is | Borrow | Avoid / gap |
|---|---|---|---|
| **Dependency Hell** (free browser, by JAMS Software, a scheduler vendor) | 12 nights; drag jobs onto a timeline before a midnight window closes, press RUN, late upstreams "slip and the slip cascades". After each night it shows your hand schedule next to their product's schedule. About 15 minutes long. | Hard window; cascading slips; "watch the night play out"; hand plan vs the machine's plan (our par). | It's a sales lead magnet (says so itself). No people, no abends to fix, no restart choices, modern cron setting, ends with "the tool beats you". Our game can end with "you become the one who writes the tool's rules". |
| **You Broke Prod** (youbrokeprod.com, free browser) | Modern cloud incidents: read logs, run commands, diagnose, fix, beat par time. | Scenarios built from real postmortems; score = time vs par + right first time + fewest steps; easter eggs got more playtest reactions than any planned feature. | Single incident, no schedule. The author says scenario design took the most time of anything. |
| **Wheel of Misfortune** (Google SRE training role-play, open-source web versions) | A game master spins up an outage; a volunteer plays the on-call engineer. | Proves the "page the on-call person at 3 AM" moment is gripping even as a role-play. | Training tool, not a game. |
| **Process Scheduling** (itch.io prototype) | You are the OS scheduler, assigning processes to CPUs under a time limit. | A commenter asked to write/tune the scheduling strategy instead of doing it by hand: supports "set rules at higher levels". | Prototype only. |
| **Data Center** (Waseku, Steam, Mostly Positive, ~850 reviews) | Build and cable racks, keep servers running. | Core loop praised ("addictive"). | Summaries call it shallow and repetitive; one reviewer could unlock every technician within an hour. Lesson: pace unlocks through a real career. |
| **SysOps/Server-Admin/Sysadmin Hell etc.** (Steam) | Small sysadmin sims, mostly a handful of reviews or not out yet. | "Random events knock your servers offline at the worst possible moment" is the pitch they all use. | No traction; none is about batch. |
| **Rail Route** (Steam, Very Positive, ~2,400 reviews) | Train dispatcher console. | Tutorial by an old dispatcher mentoring an apprentice (one critic: "one of the best tutorials ever made"). Workshop maps = endless content. | Other players call the tutorial slow and incomplete; clunky UI on Steam Deck. A mentor alone isn't enough; he has to explain the core rules. |
| **Opus Magnum / Shenzhen I/O** (Zachtronics) | Optimization puzzles. | A crude working answer is easy; the fun is improving it; histograms show your score against everyone's. | Some players find the optimization pressure frustrating; keep it optional. |
| **Papers, Please / Monday 8** | Job sims with new rules each day. | New rules and tasks per day keep the loop from repeating (Monday 8's devs said so directly). | Adding one rule can break the whole schedule; plan the progression in a spreadsheet. |
| **Factory Town, Worldwide Rush, Sweet Transit** | Logistics builders. | | Common complaint: late-game micromanagement and repetition. |

**What players like in this family:** a satisfying "optimize the pipeline" loop, clear
feedback when something bottlenecks, a mentor, endless content (maps/scenarios), and seeing
how you rank.

**What they complain about:** shallow systems, repetition once mastered, late-game
micromanagement, difficulty spikes, tutorials that don't explain the core, and not being able
to tell *why* something failed.

**Our answers, one per complaint:**
- Shallow: people with skills and moods, uncertainty (run times vary), and restart choices with real consequences.
- Repetition: the calendar (month end, quarter end, holidays, daylight saving time), new technology each level, new rules from management, and the In box.
- Micromanagement at scale: from level 4 on, the player sets rules and coverage, not job-by-job moves.
- Difficulty spikes: three difficulty trainers, plus a par plan that shows what "good" looked like.
- Why did it fail: a cause chain on the morning report ("S0C7 in DDA030 at 11:42, second fix, ACH out 0:18 late").

**Market note (pasted advice, agreed):** the veteran audience is passionate but small. The
second audience is the "thinky puzzle" crowd (Zachtronics, Rail Route players) who have never
seen JCL. Design for both: plain words first, jargon as flavor with a tooltip ("S0C7 = bad
number in the data").

---

## Part 2. How the truck game maps onto a batch night

| Truck dispatch | Batch scheduler |
|---|---|
| Warehouse doors, tractors, trailers | Initiators (by class), tape drives, scratch tapes, printers, DB2 threads, CPU |
| Store orders (loads) | Tonight's job streams by application (Deposits, ACH, Cards, GL, Payroll) |
| Sectors NE/SE/SW/NW | Business areas / applications |
| Delivery window, Leave at / Arrive by | "Not before" hold time / "Must finish by" deadline (SLA) |
| Stocking window, store opens at 7 AM | Onlines (CICS) back up at 6 AM; branches open at 9 |
| Late store order, call the store | Late input file from outside (Fed, card processor, payroll vendor); call them in the pre-batch period |
| Last week's order / store minimum | Run with yesterday's file / run without it and catch up tomorrow |
| Drivers with 5 ratings | Operators on the shift (mount speed, console attention, follows run book) and on-call people (skill, response time, specialty, mood) |
| Breakdown -> service truck ticket | Abend -> page on-call -> fix ticket (Wayne's TRRPT trouble ticket style) |
| Driver hours, overtime | Window running out; CPU over budget; call-out pay for on-call people |
| Drop trailer frees a driver | Checkpoint/restart, or splitting a job into parallel streams |
| Warm dock (cold freight sitting) | Onlines held down past 6 AM; or a file sitting unprotected before backup |
| Store manager with grudges | Application owners and business users with grudges (Branch Ops, Payroll, Accounting) |
| Warehouse managers (good/weak) | Shift operators and the tape librarian |
| Pops' plan (par) | The par plan: what a scheduler working from the averages would do |
| Week schedule (driver start times) | On-call roster for the week, operator shift schedule, change calendar |
| Holiday/sale weeks | Month end, quarter end, year end, holidays, daylight saving night |
| Static layout map | Static job network chart (who feeds whom), with the critical path marked |
| In box memos | Change requests, audit findings, user complaints, "can you run this special tonight?" |

The fit is close enough that the truck game's decided rules mostly carry over in spirit.
Two things are new: **data integrity** and **restart choices**.

---

## Part 3. Objective and how you win

### The night's goal
Get every required stream done by its deadline, keep the data correct, and don't burn more
people, CPU or overtime than the night needs.

### Deadlines (the delivery windows), an example bank night
| Deadline | Why it's real | Miss it |
|---|---|---|
| 1:30 AM ACH outbound file to the Fed | Fed window closes | Customers' payments a day late; regulator letter; big hit |
| 5:30 AM ATM balance file to the network | ATMs run on old balances | Overdraft risk; Cards owner angry |
| 5:30 AM branch reports printed, on the courier | Branches open with no reports | Branch Ops trust drops |
| 6:00 AM onlines (CICS) back up | Tellers and phones need them | The worst miss after data damage: everyone sees it |
| 7:00 AM GL trial balance to Accounting | Accounting starts the day | Minor hit, but it adds up at month end |

### Data integrity (new, and the heart of the restart decisions)
- Posting jobs update the master files. Rerunning one from the top without restoring first
  **posts the day twice** (double charges). That's the rare "instant firing" event, like the
  truck game's ignored blowups.
- Forcing a job complete when it didn't really finish lets the next job run on an empty or
  half file: statements go out wrong. Shows up the next morning as a user complaint.
- Skipping backups is fast tonight and dangerous later: when something does break, there's
  nothing to restore from.

### Score buckets (mirrors the truck's 40/25/15/15/5, numbers to tune)
| Bucket | Points | What counts |
|---|---|---|
| Deadlines | 40 | Each deadline met; late by minutes uses the free/minor/major bands |
| Data | 20 | No double posting, no bad forced completes, backups taken |
| Cost | 15 | CPU, call-outs, operator overtime vs the par plan |
| Smooth night | 15 | Pages that went unanswered, waits for tape mounts, jobs held longer than needed |
| Procedures | 10 | Run book followed, change control respected, shift log written |

Data gets more weight than the truck game's Freight bucket because data damage is the
mainframe world's cardinal sin, and veterans will expect the game to treat it that way.

### Career win and lose
Same structure as the truck game: weekly reviews, promotion after good reviews, warning ->
probation -> fired, demotion at the director levels. **Win:** you're the director on
December 31, 1999 and the Y2K rollover night goes clean. Endless mode afterwards.

---

## Part 4. What the player schedules (decisions)

Real production control decides these, so the game does too. Listed roughly in the order
they unlock.

### In the plan (clock stopped)
1. **Priority order** when jobs compete for initiators or tape drives.
2. **Not-before times**: hold a stream until the onlines are down, the input file arrives, or
   a backup finishes.
3. **Initiator classes**: how many initiators for tape jobs vs disk-only jobs. Too many tape
   initiators and jobs sit waiting for drives; too few and the tape work runs late.
4. **Deferrable work**: run tonight's REORG, purge, and full-volume backups, or push them to
   a lighter night. Skipping too often has a cost (posting slows on a disorganized table;
   auditors notice missing backups).
5. **Tape staging**: tell the operators which tapes to pull from the library ahead of time.
6. **Online down/up times** (higher levels): bargain with the business. Keep CICS up later =
   happy users, shorter window.
7. **On-call coverage**: who is primary for each group, shift swaps, a backup for the holiday.
8. **Change control**: let tonight's program changes go in, or defer them. New code is where
   S806 and S0C4 come from, but the application owners push hard.
9. **Specials**: a user asks for a one-time rerun or extra report tonight; fit it in or say no.

### During the run (clock moving)
10. **Abend response**: page who? Restart from the failing step, rerun from the top (after a
    restore), bypass and notify, or hold everything behind it.
11. **Cancel or wait**: a job running double time: is it a loop (cancel it) or just a big
    night (let it run)?
12. **Reprioritize** when the critical path changes.
13. **Call the business** before a deadline is missed (warned early costs less trust, like
    the truck game's late-order calls).

### At higher levels (rules instead of moves)
14. Standing rules: "ACH stream always outranks GL", "never more than 2 tape initiators
    before midnight", automatic restart for certain abends.
15. Split a big job into parallel streams by account range (costs programmer time; pays off
    every night after).
16. Buy hardware: more tape drives, the tape robot, a second CPU.
17. Write weekly goals for the shift leads and production control staff below you.

---

## Part 5. What the player needs to see to decide well

This answers Wayne's "what info do they need". Each item says where it lives (screens in Part 6).

### For every job (job card, screen 02 and the planning timeline)
- Job name, application, what it does in plain words.
- Average run time **and the range** from its last 10 runs (P50 and P90), plus tonight's
  volume factor (month end x2.5).
- Resources: initiator class, tape drives, files it needs alone (exclusive), DB2.
- Predecessors and successors; which deadline(s) it feeds.
- **Restart rules from the run book**: restartable from a step? Needs a restore first? Can
  it be bypassed?
- Risk flags: abended in the last 30 days, new code tonight, depends on an outside file.
- Owner group and who's on call for it tonight.

### For the whole night (timeline, network chart)
- **Slack per deadline**: projected finish vs deadline, from the current plan. Green / TIGHT / LATE stamps (same stamps as the truck game).
- The critical path, highlighted.
- What's free at time X (initiators, drives, people): the truck game's slider, reused.

### People
- Operators on the shift and their strengths (one fast on tape mounts, one who misses
  console messages after 3 AM).
- On-call roster with shift changes during the night, skill, response time, specialty,
  mood (paged twice this week already?).

### Outside the shop
- Input file ETAs and their history ("the card processor file was late 3 of the last 10 nights").
- Calendar: month end, holiday tomorrow, daylight saving tonight.
- Tonight's changes from change control.

### Plain-language layer
Every code (S0C7, SB37, S322, JCL error, enqueue wait) shows a one-line meaning and a likely
cause on hover. Veterans can turn it off.

---

## Part 6. Screens

Same shape as the truck game's screen list; most are a reskin of a truck screen.

| # | Batch screen | Truck screen it reuses |
|---|---|---|
| 01 | Pre-batch desk: turnover log from day shift, change calendar, call the late file, on-call roster check, In box. Game time per task, like the truck pre-order desk. | 01 pre-order desk |
| 02 | Tonight's work: streams grouped by application, volume, deadlines, risk flags | 02 orders (by sector) |
| 03 | Resources board: initiators, tape drives, scratch tapes, printer and forms | 03 fleet board |
| 04 | Job network chart: who feeds whom, critical path marked, deadlines as end points | 04 map |
| 05 | Planning: timeline by initiator/drive/person, priorities, not-before, must-finish, warnings, par | 05 planning |
| 06 | Console / active board (run phase): queues (waiting, running, held, done), scrolling console messages, mount requests | 06 warehouse board |
| 07 | Abend ticket and pager | (new; modeled on TRRPT trouble tickets) |
| 08 | Business board: each application owner's deadlines and mood | 07 store board |
| 09 | Morning report: grade, cause chain, replay, trainer comments, week so far | 09 after-shift |
| 10 | In box | 10 In box |
| 11 | Tape library: scratch pool, tapes out for offsite, mounts pending | 11 yard list |

### Sketch: 05 planning timeline

```
+--------------------------------------------------------------------------+
| PLANNING (clock stopped)     Thursday, Night 4     6:40 PM   MONTH END    |
+--------------------------------------------------------------------------+
| [Timeline] [Network] [Week on-call]                Streams: 6  Jobs: 41   |
|--------------------------------------------------------------------------|
|            7P   9P   11P  1A   3A   5A   7A                              |
| INIT A1    ..==DDA010==DDA030=========.........                          |
| INIT A2    ....ACH010.|ACH020==ACH030=ACH040>                            |
| INIT T1    ..BKP-VOL01======.......DDA050====                            |
| TAPE 1-4   ##..####......##########                                      |
|--------------------------------------------------------------------------|
| DEADLINES          projected   slack                                     |
|   ACH to Fed 1:30A   12:55A     0:35   OK                                |
|   ATM file  5:30A     5:10A     0:20   TIGHT                             |
|   CICS up   6:00A     5:25A     0:35   OK                                |
|--------------------------------------------------------------------------|
| ! DDA030 P90 run 2:10 at month end; ATM slack gone if it runs long       |
| ! Card file late 3 of last 10 nights; CRD010 held until it lands         |
|--------------------------------------------------------------------------|
| Par plan: CPU 6.1 hrs, ATM 5:02A    Yours: 6.4, 5:10A   [Ask Doris]      |
|                                              [Start batch >>]            |
+--------------------------------------------------------------------------+
```

### Sketch: 06 console (run phase)

```
+--------------------------------------------------------------------------+
| CONSOLE                       12:14 AM   [||] [1x] [2x] [4x]              |
+--------------------------------------------------------------------------+
| RUNNING                     | WAITING              | HELD                 |
| DDA030  0:52 of ~1:20       | ACH030 (DDA030)      | CRD010 file late     |
| ACH020  0:06 of ~0:10       | DDA040 (DDA030)      |                      |
| BKP-VOL02 tape 2 of 3       | GL010 (init)         |                      |
|--------------------------------------------------------------------------|
| 12:11  MOUNT TAPE VOL 004417 ON DRIVE 2  (Marv got it, 0:03)             |
| 12:13  ACH020 ENDED RC=0000                                              |
| 12:14  DDA030 ABEND S0C7  STEP POST02          <- [Open ticket]          |
+--------------------------------------------------------------------------+
```

### Sketch: 07 abend ticket

```
+--------------------------------------------------------------------------+
| TICKET 0412   DDA030 ABEND S0C7 (bad number in the data)   12:14 AM      |
+--------------------------------------------------------------------------+
| Run book: restartable at STEP POST02. DO NOT rerun from top without      |
|           restore (posts twice).                                         |
| Feeds: ACH030 -> ACH to Fed 1:30A (slack now 0:21), ATM file, CICS up    |
|--------------------------------------------------------------------------|
| ON CALL  Deposits   Gary F.  until 2A  skill B  answers ~10 min  paged 2x |
|                     Lena W.  after 2A  skill A  answers ~3 min           |
|          DB2        (you can call the DBA too, costs a call-out)         |
|--------------------------------------------------------------------------|
| [Page Gary]  [Wake Lena early]  [Hold successors]  [Bypass + notify]     |
+--------------------------------------------------------------------------+
```

### Sketch: 09 morning report cause chain

```
WHAT COST YOU TONIGHT
 12:14A DDA030 S0C7 -> Gary's first fix failed (bad restart point)
        -> second fix 1:02A -> ACH030 started 0:48 late
        -> ACH to Fed sent 1:44A, 14 min LATE (minor)          -6
 Par plan held CRD010 until the file landed; you released it at 9P:
        JCL error, 25 min lost, no deadline hit                 -1
GOOD CALLS
 Staged month-end tapes before 10P: no mount waits             +2
```

---

## Part 7. Same UI as the truck game? Same engine?

**Recommendation: same engine, same framework, shared components, its own skin.**

### Share (build once, use in both)
- The step-by-step simulation core pattern: clock, seeded random (same seed + same moves =
  same night), activity log, playback for replay, disruptions.
- Grading framework: buckets, free/minor/major bands, bonus cap, letter grades, weekly goals,
  reviews, the career ladder engine.
- Par search: the truck's greedy + random search ports straight over. A batch night is a
  textbook "jobs with predecessors and limited resources" problem, and list scheduling with
  random priority tweaks is the standard method for it.
- UI components: timeline with tabs and the "what's free at" slider, board tables, In box,
  trainer sticky note, rubber stamps, report card, replay.
- Accessibility: large fonts, high contrast, pause and speed control (pasted advice, agreed;
  good for the truck game too).

### Separate
- Content and rules (jobs, abends, restarts, data integrity).
- The skin: the truck game is "paper + 80s modern". This one could be the **3270 green
  screen for the console and job cards, with paper touches** (run book pages, the shift log,
  green-bar printout for the morning report, a pager). A high-contrast/light theme option for
  older eyes.

### When to share
Don't refactor the truck code now. Build the batch core in its own C# project, copy what it
needs, and pull the common parts into a shared library once both games use them. Copying
twice, then extracting, is safer than guessing the shared design up front.

### Engine and platform (pasted advice weighed)
- The pasted advice leans to **Unity** for mobile. We already have Godot 4.7 + C# installed,
  a planning screen prototype running on the truck core, and a pure C# core, so switching
  costs real time for a phone port that's not on the plan yet.
- Real risk to check: Godot's C# export to **Android works** (needs .NET 9 on 4.5+), but
  **iOS C# export was still marked experimental** in what I found. If the Facebook group says
  "iPad", do a tiny Godot iOS test export early (needs a Mac either way, Unity too). Because
  the core is plain C#, moving the display layer to Unity later would be a contained job.
- Platform order (pasted advice, agreed): PC first (Steam + a direct download), tablet if the
  group asks, phone last or never. A dense schedule board doesn't fit a phone.

---

## Part 8. Career ladder and era (suggestion)

| Lvl | Title | Rough year | New in this level |
|---|---|---|---|
| 1 | Computer Operator Trainee | 1983 | One CPU, reel tapes, a few streams. Priorities, holds, tape mounts, page on-call with the run book. Trainer handles the rest. |
| 2 | Computer Operator | 1984 | Cartridge tapes (faster mounts); month end; more streams |
| 3 | Senior Operator / Shift Lead | 1985 | DB2 arrives (deadlocks, image copies); you direct the other operators |
| 4 | Production Control Analyst | 1987 | You build the schedule: initiator classes, deferrable work, change control |
| 5 | Production Control Supervisor | 1988 | On-call roster, the tape robot, standing rules; last level the trainer can be called |
| 6 | Operations Manager | 1990 | Budget, hardware buys, a scheduler product replaces hand scheduling (you write its rules) |
| 7 | Data Center Manager | 1993 | Second site / DR test, sysplex, more applications (a merger) |
| 8-10 | Director of Computer Operations | 1995-1999 | Hire/replace leads, outsourcing threat, Y2K remediation, the rollover night |

- (pasted advice) offered an era picker. Suggest instead: **the career is the timeline**,
  technology arrives as you climb. An era picker can come later for free play.
- Scheduler product names: never use real ones (CA-7, Control-M, TWS) or "IBM" in the title,
  logo or art. Make up a product name. Generic terms (JCL, initiator, abend, S0C7) are just
  how the work is described; still worth a quick trademark check before naming the game.

---

## Part 9. Characters

- **Trainers** (one per difficulty, like Pops / Marge / Dale; names are placeholders):
  - Novice: Doris M., 25 years on the console, patient, a story with every tip.
  - Normal: Ken T., facts only, lets you decide, straight talk at the morning report.
  - Expert: Lyle B., passed over for your job, leaves out the one thing that matters.
- **On-call people** (from IDEAS.md, Wayne's idea): skill (fixes right the first time or a bad
  restart), response time, specialty (DB2, JCL, CICS, VSAM, tape, sysprog), mood. Paging too
  often makes them slower; grudges carry over. Wayne suggested modeling them on real on-call
  people he worked with, names changed. Like the Safeway lunch-table reminder for Hearts,
  maybe ask about one person per session.
- **Operators on the shift:** tape mount speed, console attention, run-book discipline.
- **Application owners:** Branch Ops, Payroll, Accounting, Cards. They remember missed
  deadlines and push changes in at the worst times.

---

## Part 10. Events and problems (the variety list)

| Event | What the player sees | Choices |
|---|---|---|
| S0C7 bad data | Abend in a posting job | Page; fix the record and restart at the step; bypass the record |
| SB37 / SD37 out of space | Abend in a sort or extract | Operator can add space and restart (if the run book allows) |
| S322 / long runner | Job at 2x its average | Loop? cancel. Big night? wait |
| S806 / JCL error | Right after a change went in | Back out the change, or page the programmer |
| Dataset enqueue wait | Two jobs need the same file alone | Reorder priorities |
| DB2 deadlock or timeout | One job fails, one waits | Rerun the loser after the winner |
| Wrong tape mounted / tape I/O error | Job waits or fails | Operator retries; the librarian finds the backup copy |
| Late outside file | Stream held | Wait, run with yesterday's, or skip and catch up |
| Printer: special forms (check stock) | Print job waits for a forms change | Batch the check prints together |
| Operator calls in sick | One person short | Slower mounts, more missed messages |
| Daylight saving night | 2 AM happens twice (fall) or never (spring) | Time-based jobs run twice or not at all if you don't plan for it |
| CPU outage / IPL | Everything stops 20-40 min | Re-plan the rest of the night |
| Month end / quarter end / year end | 2-4x volume, extra streams | Plan days ahead |
| Auditors | In box memo: show backups for the last 30 nights | Procedures bucket |

---

## Part 11. Level 1 night (sketch, numbers made up)

- Fictional regional bank, name TBD. One CPU, 6 initiators (4 disk, 2 tape), 4 tape drives,
  one printer. Window 7:00 PM to 6:00 AM.
- Streams: Deposits (DDA010 extract -> DDA020 sort -> DDA030 post -> DDA040 interest ->
  DDA050 statements -> DDA060 branch reports), ACH (receive -> edit -> post after DDA030 ->
  build -> transmit by 1:30 AM), ATM file by 5:30 AM, GL by 7:00 AM, housekeeping (backups,
  one REORG, deferrable). About 25 jobs.
- People: 2 operators; on-call Deposits programmer, ACH programmer, DBA, systems programmer.
- Player jobs at L1: priorities, not-before holds, defer or run the REORG, respond to abends
  using the run book, decide who to page. Trainer handles initiator classes, tape staging,
  change control in the background and mentions them.

---

## Part 12. Effort (rough, to redo when decided)

The truck estimate (12/3) is ~1,200-1,900 hours to a Steam v1 with levels 1-5. With the
shared core, grading, timeline and board components already built, a batch v1 with levels
1-5 might be ~800-1,300 hours. The biggest new costs are scenario writing (the You Broke Prod
author said scenarios took the most time) and the abend/restart rules. Guess only; not a plan.

---

## Questions for Wayne (one at a time, when he's ready)

1. ANSWERED 2026-12-05 (setting.md): a bank works; the player chooses from several companies,
   each focused on one sector. Start at one company, change to other sectors moving up
   (career-driven vs player's choice: TO DECIDE LATER). Work is BANK ONLY for now.
2. ANSWERED 2026-12-05 (levels.md): operator trainee, with a few light scheduling choices
   from Night 1.
3. ANSWERED 2026-12-05 (scheduling_model.md): priorities and holds, with drag as a shortcut
   or override.
4. ANSWERED 2026-12-05 (era_and_history.md): career as a timeline, 1983 to Y2K; intro gives
   history of 1984-2000.
5. ANSWERED 2026-12-05 (look_and_feel.md): green screen + paper with a high-contrast option;
   also trying the truck blend; mock-ups made, pick pending.
6. PENDING (Wayne, 2026-12-05): Wayne will check with the Facebook group first. Some members
   don't want people selling things there, and a game post might count as selling. Ask again later.
7. ANSWERED 2026-12-05: truck first, then batch. Wayne may jump back and forth between the truck
   game, the batch game and Hearts, e.g. working on another project while Claude does long coding.

## Sources (searched 2026-12-05)

- Dependency Hell (JAMS Software): https://jamsscheduler.com/dependency-hell/
- You Broke Prod write-up: https://dev.to/cdnsteve/how-i-turned-my-worst-on-call-nightmare-into-a-browser-game-36fa
- Wheel of Misfortune: https://github.com/dastergon/wheel-of-misfortune
- Process Scheduling prototype: https://boxoforeos.itch.io/process-scheduling
- Data Center (Steam): https://store.steampowered.com/app/4170200/Data_Center/ and summary https://vaporlens.app/app/4170200/data_center
- Server-Admin Simulator: https://store.steampowered.com/app/5065720/ ; SYSADMIN HELL: https://store.steampowered.com/app/4369080
- Rail Route: https://store.steampowered.com/app/1124180 ; review https://boilingsteam.com/rail-route-review/ ; summary https://vaporlens.app/app/1124180/rail_route
- Opus Magnum design: https://www.pcgamer.com/perfectly-solving-opus-magnums-puzzles-is-impossible-but-thats-ok
- Monday 8 (varied daily tasks): https://riggnarock.itch.io/monday-8-dev-tools-edition
- Godot C# platform state: https://godotengine.org/article/platform-state-in-csharp-for-godot-4-2/ ; .NET 9 for Android in 4.5: https://docs.godotengine.org/en/stable/tutorials/migrating/upgrading_to_godot_4.5.html
- Mainframe batch operator duties (TWS, Control-M, CA-7, ZEKE; abend restarts): https://www.ziprecruiter.com/e/What-is-a-Mainframe-Batch-Operations-job
