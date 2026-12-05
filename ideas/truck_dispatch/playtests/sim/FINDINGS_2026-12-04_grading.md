# Grading test runs (Claude, 2026-12-04)

After the goals and grading were set (buckets 40/25/15/10/10, bars, bonus +10 cap, grade capped
at 100 + extra credit), five plans were each run on 20 different nights of luck (seeds 1-20).
The grade weights are still the draft; nothing here is decided.

## New test plans
- **test_06_decent.txt**: the careful plan with five realistic slips (two cold runs not held
  until midnight, a trailer another driver needs, one store's cooler pallets left off, no arrive
  time on the day-only store).
- **test_07_no_holds.txt**: the careful plan with every ARRIVE removed: trucks leave as soon as
  they're loaded ("keep them moving").

## Results (20 nights each)

| Plan | Score before bonus | Night grade | Letters | Extra credit |
|---|---|---|---|---|
| test_03 careful | 94-96 | 100 every night | 20 A | about 4 |
| test_07 no holds | 83-86 | 90-93 | 20 A | 0 |
| test_06 decent, sloppy in spots | 69-72 | 71-74 | 20 C | 0 |
| test_02 novice who read the rules | 11-17 | 11-17 | 20 F | 0 |
| test_01 very new player | 17-18 | 17-18 | 20 F | 0 |

## What it shows

1. **The order is right.** Careful > no holds > decent > novices, every night.
2. **Luck barely moves the grade** (a 2-4 point spread for the same plan). Grades come from the
   plan, which is fair. A night will need run-phase events (breakdowns, rush orders, call-ins) to
   add swing and decisions; those are planned for screen 08.
3. **Nothing lands in B or D yet.** We need more middle-of-the-road test plans. The two novice
   plans were written for the old, smaller orders, so they're short everywhere and score
   very low; a novice plan written for tonight's orders would show where a real beginner lands.
4. **"No holds" still gets an A.** Sending cold freight as soon as it's loaded cost only about
   2 points (9.5 pallet-hours of warm dock), and its dock waits and a crowded B101 before the
   10 PM crew cost the whole Smooth night bucket (10). Bonus then pulled it back to an A.
   Question: should cold landing early cost more? E.g. -1 per 2 pallet-hours instead of per 5.
5. **The Smooth night bucket fills up fast.** Three or four majors use up all 10 points; after
   that, more problems cost nothing. Both the decent and no-holds plans hit zero there. Options:
   make majors -2 instead of -3, or make the bucket 15 points.
6. **The careful plan maxes out at 100 every night** with about 4 extra credit. That's fine for
   a near-perfect plan, and extra credit is what separates the best players (option B working as
   intended). The cost par is still the rough stand-in; the real Pops' plan may be tighter.

## Suggested next steps
- Write two more personas for tonight's orders: a real beginner and a "B" player.
- Decide items 4 and 5 above (warm dock weight, Smooth night bucket).
- Build the real cost goal (Pops' plan) to replace the stand-in par.

## Update (Wayne, 2026-12-04): warm dock -1 per 2 pallet-hours; Smooth night 15 points
(Rules lowered to 5 to keep 100; Wayne to confirm.) Re-run, 20 nights each:

| Plan | Before bonus | Night grade | Letters |
|---|---|---|---|
| Careful | 94-96 | 100 | A |
| No holds | 77-83 | 84-90 | B, sometimes A |
| Decent, sloppy in spots | 64-69 | 66-71 | C or D |
| Novices | 11-15 | 11-15 | F |

## Drop trailers test (test_08_drops.txt, 2026-12-04)
The simulator now supports `DROP` on the last stop of a run (the store crew unloads it after
10 PM; the trailer holds the one dock until it's empty), swaps (a later drop takes the empty
home), `BOBTAIL` runs to fetch an empty, and `--night night_01_plus2.json` (2 extra dry vans,
TR13-TR14). Trailers still at a store at the end of the night are listed.

test_08 = the careful plan with the dry loads to B101, A103 and B105 dropped (two drops each;
the second swaps the first home).

| Run | Trailers | Paid hours | Overtime | Idle | Short stores | Left at stores | Grade |
|---|---|---|---|---|---|---|---|
| Careful (no drops) | 12 | 72:07 | 10:44 | 3:44 | 0 | 0 | 100 A |
| Drops | 14 (+2) | 73:52 | 11:55 | 7:24 | 0 | 3 | 99 A |
| Drops | 12 | 71:35 | 10:23 | 12:03 | 3 | 3 | 83 B |

What it shows:
1. **Drops need spare trailers.** With the normal 12, two drop runs had no trailer and a third
   run's trailer was still sitting at a store: 3 stores came up short. With 2 extra dry vans it
   worked.
2. **Just swapping drops into the same plan doesn't save money.** The drops freed about 2 hours
   of early-evening driver time, but those drivers then waited for the after-midnight cold wave.
   Overtime comes from the late work, so paid hours stayed about the same (73:52 vs 72:07).
3. To pay off, the plan has to be built around drops: e.g. start some drivers later (the early
   dry wave goes faster with drops), or give the freed drivers runs that would otherwise be
   overtime for someone else.
4. Three trailers were still at stores at the end of the night (normal for the last drop at a
   store; picked up tomorrow) and drivers drove about 1:26 with no trailer coming back from drops.


### Redo with Wayne's rule: full trailers only, fleet now 14 trailers
| Run | Paid hours | Overtime | Idle | Left at stores | Grade |
|---|---|---|---|---|---|
| Careful (no drops) | 72:07 | 10:44 | 3:44 | 0 | 100 A |
| 8a: drops at the busy two-load stores (B101, A103, B105) | 75:53 | 13:15 | 7:12 | 2 | 96 A |
| 8: drops at the one-load stores (C106, C110, D108) | 70:39 | 9:46 | 4:07 | 3 | 100 A |

- **Where you drop matters.** At a one-dock store the dropped trailer holds the dock until the
  crew empties it after 10 PM. At the busy stores that pushed the second dry delivery later and
  caused a cascade (a 1-hour dock wait at A103): worse than no drops.
- **At the one-load stores drops paid off:** about 1:30 fewer paid hours and an hour less
  overtime than the careful plan (Gus's overtime 3:06 -> 2:15). The cold still arrives after
  midnight, after the crew has emptied the trailer.
- Cost: 3 trailers left at stores overnight (one fewer each for tomorrow), and drivers came back
  bobtail (3:11 of driving with no trailer; the same drive they'd make anyway).
- A good planning lesson for the game: drop where the dock isn't needed again soon.

## New test: test_09_expert (2026-12-04)
An expert plan built from test_08 (drops at the one-load stores), cutting overtime with start
times: Dottie starts 9:35 PM (both B101 dry loads after the 10 PM crew), Vernon 9:40 PM, Walt
8:45 PM, Hank 1:00 AM; Ray (done inside his 8 hours) takes C102's cooler run off Walt. Five
drafts, each fixing what the planner warnings showed.

All plans, 20 nights of luck each:

| Plan | Paid hours | Overtime (avg) | Grade |
|---|---|---|---|
| test_09 expert | 65:45-68:47 | 7:18 | 85-100 (A, sometimes B) |
| test_08 drops | 69:28-72:12 | 9:38 | 100 A |
| test_03 careful | 71:09-73:02 | 10:42 | 100 A |
| test_07 no holds | 70:36-72:47 | 10:26 | 84-90 (A/B) |
| test_06 decent | 74:38-77:23 | 13:23 | 66-71 (C/D) |
| test_02 novice | 80:31-81:58 | 16:51 | 11-12 F |
| test_01 novice | 72:47-74:04 | 11:30 | 12-15 F |

- The expert plan saves about 5 paid hours and 3.5 hours of overtime a night over the careful
  plan, but it's tighter: bad-luck nights bring dock waits and late departures, so its grade
  swings from 85 to 100, while the careful plan gets 100 every night.
- Question for Wayne: is that the right balance? Right now saving 5 paid hours (about 7%) is
  worth only a few points, less than the smooth-night problems a tight plan risks. Options:
  make the cost bucket reward savings below the target, or let "beat the target" bonus start
  sooner.
