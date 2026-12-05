# Screen 5: Planning (build loads and routes)

Redone 2026-12-05 (Claude's best guess, to discuss) with the 12/4 decisions: Night 1's bigger
orders (24 loads), the weekly start-time schedule, Leave at / Arrive by, auto-filled load
point / reefer setting / bulkheads, drops (full trailers only), smart trailer pickers,
timeline tabs, planner warnings, and Pops' plan as the cost target. The first version's
Earl/C102 mix-up is gone: C102's freight now shows as ready at 11:00 PM.

## In plain words (Wayne, 2026-12-03)
Go down the driver roster and give each driver their runs (trips), using the tractors and
trailers that are available, until the whole night is scoped out. Then press Start night.
A run = one trip: load at a warehouse, drive to the store(s), unload (or drop), come back.

## 5a: Driver plan

```
+----------------------------------------------------------------------+
| PLANNING  (clock stopped)    Monday, Night 1       6:20 PM   Week 1  |
+----------------------------------------------------------------------+
| [Driver plan] [Timeline]  [Week schedule]     Loads left: 18 of 24   |
+----------------------------------------------------------------------+
| DRIVER D16 Dottie S.  FAST/FAST  Starts 9:35P (this week)  Hrs 3:10  |
|----------------------------------------------------------------------|
| RUN 1  T01 + TR01 dry van [v]      Loads at GW (auto)                |
|   Leave at [ 9:50P ]   or Arrive by [ 10:05P ]                       |
|   Stop 1  B101 Elm Street  D24       arr 10:05P  unload 0:36  OK     |
|   Back to GW 10:56P                       [ ] DROP (full trailer)    |
|----------------------------------------------------------------------|
| RUN 2  T01 + TR02 dry van [v]      Loads at GW (auto)                |
|   Stop 1  B101 Elm Street  D21       arr 11:12P  unload 0:36  OK     |
|   Back to GW 12:03A                                                  |
|----------------------------------------------------------------------|
| [+ Add run]  [Edit]  [Remove]                    [Next driver >>]    |
+----------------------------------------------------------------------+
| UNASSIGNED (pallets)               DRY  COOL  FRZ                    |
|   A103 Harbor Plaza                 18    19   10                    |
|   C102 Mill Road (late order)       24     8    3  ready 11:00P      |
|   ...  (tap to see all 18)                                           |
+----------------------------------------------------------------------+
| PLANNER WARNINGS (average times)                                     |
|   ! TR07 due back 1:59A; Gus's R2 needs it 2:10A      TIGHT          |
|   ! B101: cold lands 11:52P (grace period)              TIGHT        |
|   ok Dottie: 3:10 of 8:00 straight time; 2:16 of 10:00 driving       |
+----------------------------------------------------------------------+
| Pops' plan: 69:58 paid hrs   Yours so far: 21:40   [Ask Pops]        |
|                                                 [Start night >>]     |
+----------------------------------------------------------------------+
```

Notes
- **Loads at** is filled in by the game (cold at PW, dry at GW). The reefer setting and the
  multi-temp bulkheads are filled in too; the player can change the reefer setting.
- **Leave at / Arrive by**: set one and the game works out the other from the average drive.
  The warehouse times the loading to finish just before the truck leaves.
- **DROP** is only offered for a full trailer going to one store, and greys out with a
  reason when the next truck would need that dock before the stockers can empty it.
- The driver line shows his start time for the week (set on the Week schedule tab) and how
  much of his 8 straight-time hours the runs use; over 8 shows in red as overtime.
- **Pops' plan** is the cost target for the night (computed; see goals_and_scoring.md).

## 5b: Trailer picker (tap [v] next to the trailer)

```
+----------------------------------------------------------------------+
| PICK A TRAILER for Dottie R2 (leaves about 11:00P)                   |
+----------------------------------------------------------------------+
| Trailer  Type         Where      Free at   Next use                  |
|----------------------------------------------------------------------|
| TR02     dry van      GW yard    now       -                  [Pick] |
| TR13     dry van      GW yard    now       -                  [Pick] |
| TR01     dry van      on road    10:56P    Dottie R1 back     [Pick] |
| TR03     dry van      at A103    ~10:45P   dropped, crew empty       |
| TR06     dry van      at C106    tomorrow  left at store             |
|----------------------------------------------------------------------|
| Greyed: not free in time, or the wrong type for this load.           |
+----------------------------------------------------------------------+
```

## 5c: Night timeline (tabs)

One row per driver, tractor, trailer, door, or store dock, 6 PM to 8 AM. Same bars on every
tab. Drag the marker for "What's free at".

```
+----------------------------------------------------------------------+
| PLANNING  (clock stopped)    Monday, Night 1       6:30 PM   Week 1  |
+----------------------------------------------------------------------+
| [Drivers] [Tractors] [Trailers] [Doors] [Store docks]                |
|----------------------------------------------------------------------|
|           6P  8P  10P 12A 2A  4A  6A  8A                             |
|           |   |   |   |   |   |   |   |                              |
| D16 Dot   .......===U=-=U==-.FFF=..CC=......   (8:31 paid)           |
| D11 Earl  ..==D-..====U==...CC=U=..=CC=......  (9:01 paid)           |
| D18 Hank  ..........................==D==CCC=  late starter          |
|----------------------------------------------------------------------|
| WHAT'S FREE AT  [<]  10:00 PM  [>]                                   |
|   Drivers: Earl (back 10:20P), Ray (back 10:41P)                     |
|   Trailers: TR02, TR13 (GW yard)    Doors: GW 2, GW 4, PW 1-3        |
|----------------------------------------------------------------------|
| = driving  U unload  D drop  C cold  F frozen  . off/idle            |
+----------------------------------------------------------------------+
```

## 5d: Week schedule (before Monday night)

Drivers are union and keep the same start time all week (12/4). Start times are staggered
inside a 2-hour window; one driver may start late for the day store. Store-hour changes
for the week (given a week ahead) show here too.

```
+----------------------------------------------------------------------+
| WEEK SCHEDULE                Week 1 (Mon-Sat)   set before Monday    |
+----------------------------------------------------------------------+
| Start window: [ 7:40P ] to 9:40P  (2 hours)                          |
|----------------------------------------------------------------------|
| Driver           Start    Note                                       |
| D11 Earl H.      7:40P                                               |
| D15 Gus N.       7:40P                                               |
| D12 Ray D.       7:45P                                               |
| D17 Walt B.      8:45P                                               |
| D16 Dottie S.    9:35P                                               |
| D13 Vernon P.    9:40P                                               |
| D18 Hank R.      1:00A    LATE STARTER (day store D104)              |
|----------------------------------------------------------------------|
| Store hours this week: no changes                                    |
| Next week:  C110 Summit opens 11P (road work)        NOTICE          |
+----------------------------------------------------------------------+
| [Pops' suggestion]                           [Lock the week >>]      |
+----------------------------------------------------------------------+
```

## Notes
- On a phone, the driver plan, unassigned list, and warnings may be three swipe panels.
- Night 1 numbers come from playtests/sim (the expert test plan and Pops' plan).
