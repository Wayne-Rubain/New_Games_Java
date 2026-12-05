# Night simulator (paper-playtest helper)

A throwaway Python prototype that runs one night from a typed plan and writes a shift report.
It is for testing the rules and screens, not the real game (that will be Godot + C#).

## Files

| File | What it is |
|---|---|
| sim_night.py | The simulator |
| night_01.json | Tonight's orders, the C102 options, and the (PT) playtest rule numbers |
| inputs/*.txt | Plans to run: test_01/02 novice (old smaller orders), test_03 careful (control), test_04 extra-freight rules, test_05 idle-could-cover, test_06 decent but sloppy, test_07 no holds, test_08 drop trailers, test_09 expert, test_10 real beginner, test_11 two slips, test_12 three slips, pops_plan_night_01 (Pops' plan, 59:59), pops_plan_first_69_58 (the first one), pops_plan_best_of_20 (60:26, idle on OT), pops_plan_no_slack (59:45, runs late on real nights) |
| pops_plan.py | Builds Pops' plan (the cost goal) for a night: `python pops_plan.py --tries 6000` |
| FINDINGS_2026-12-04_grading.md | Grades across 20 nights of luck for each plan |
| results/*_report.txt | Shift reports, one per run |
| FINDINGS_2026-12-04.md | What the first test runs turned up |
| FINDINGS_2026-12-05_csharp.md | From the C# core: the target is too easy (20-seed search), grades bunch at 100, B is nearly empty |

The real game's core is now in C# (repo Truck_Dispatch); it gives the same reports as this
simulator and is much faster (`sweep`, `week` and `pops` commands, see that repo's README).

Store, driver, trailer and drive-time data come from ../../data/*.csv.

## How to run

Open a terminal in this folder (`playtests\sim`) and type:

```
python sim_night.py inputs\test_01_novice.txt
```

The report prints on screen and is saved as `results\test_01_novice_report.txt`.

Options:
- `--seed 7` runs the same plan with different traffic and dock luck (saved as `..._seed7_report.txt`).
- `--flat` uses the plain average times, no ups and downs (saved as `..._flat_report.txt`).

Without options it always uses seed 1, so the same plan gives the same report every time.

## Making your own plan

Copy one of the inputs (for example `test_03_careful.txt`), rename it, change the lines, and
run it. Anything after `#` on a line is a comment. Format (same as the packet):

```
C102: CALL                                   (or LAST WEEK, or MINIMUM)

D16 Dottie start 7:35P                       driver number, name, start time
  R1 T01 TR01 dry GW              B101 D24
  R2 T01 TR09 reefer FROZEN PW   LEAVE 11:45P B101 F5 / B105 F5 / A103 F6
```

- R1, R2... = runs, in order. Tractor, trailer, then stops separated by `/`.
- Pallets: D = dry, C = cooler, F = frozen.
- `LEAVE 11:45P` = hold the loaded truck until that time. Or `ARRIVE 12:15A` = when it should
  get to the first stop; the leave time is worked out from the average drive.
- `DROP` after the last stop's pallets (e.g. `B101 D24 DROP`) leaves the trailer at the store;
  a later drop there swaps the empty home. `R3 T01 BOBTAIL B101` = tractor alone fetches an empty.
- Only a full trailer going to one store can be dropped (Wayne 12/4).
- `--night <file>` runs a different night file (default night_01.json).
- PW / GW / PW+GW and COOL / FROZEN are optional: the game works them out from the freight.
- The report opens with PLANNER WARNINGS: what the planning screen would show, worked out on
  plain average times before the night runs.

To change the rule numbers (load time, hook time, the midnight cold rule, etc.), edit
night_01.json.

## What the report shows

Plan checks (before the night), deliveries by store, driver hours, the night timeline
(drivers, loading doors, store docks), the scorecard, the details behind each scorecard line,
the full night log, and Pops' comments.

## Known shortcuts in the simulator

- Runs are worked out in order of when each driver is ready; a real dispatcher could
  reshuffle. Good enough to spot the problems.
- Tractor location is ignored (any tractor is at the right warehouse).
- Driver ratings: drive speed, unload speed, and Gus being new. Reliability and equipment care
  don't do anything yet.
- No breakdowns, call-ins during the night, or rush orders yet.
