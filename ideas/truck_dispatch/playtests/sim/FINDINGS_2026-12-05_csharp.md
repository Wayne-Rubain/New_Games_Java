# Findings from the C# core (Claude, 2026-12-05)

The night simulator and Pops' plan are now ported to C# (repo Truck_Dispatch). The C# version
gives the same reports as the Python one, character for character, and runs about 1000 times
faster, so it can test far more. Nothing here is decided; these are for discussion.

## 1. Pops' plan (the cost goal) is too easy to beat

The stored target, 69:58 paid hours, came from one search (6000 tries, seed 7). The C# search
reproduces it exactly in 3.4 seconds, so it ran the same search with 20 different seeds:

| Seeds | Best clean plan found (average times) |
|---|---|
| 13 | 60:26 |
| 8, 3, 1, 9 | 62:43 to 63:04 |
| most others | 63:00 to 66:44 |
| 7 (the stored one) | 69:58 |

Seed 7 was the unlucky one. The real best is at or below 60:26, cheaper than my hand-built
expert plan (62:26). The 60:26 plan is saved as `inputs/pops_plan_best_of_20.txt`.
`night_01.json` still says 69:58; changing it changes every grade, so it's Wayne's call.

## 2. Real nights run 5-10% over average times

The best-of-20 plan is 60:26 on average times but 63:30 to 66:34 on 20 nights of normal luck.
That backs Wayne's idea of building normal delays into the target (the open question "par on
average times vs. real-night delays").

## 3. The grade bunches at 100, and B is nearly empty

Every plan, 20 nights of luck each, under today's grading:

| Plan | Grade | Letters | Paid hours | Before bonus |
|---|---|---|---|---|
| pops_plan_best_of_20 | 100 | 20 A | 63:30-66:34 | 96-98 |
| pops_plan_night_01 (69:58) | 100 | 20 A | 72:42-74:46 | 93-94 |
| test_03 careful | 100 | 20 A | 71:09-73:02 | 98-99 |
| test_08 drops | 100 | 20 A | 69:28-72:12 | 97-99 |
| test_09 expert | 89-100 | 19 A, 1 B | 65:08-68:05 | 84-95 |
| test_11 two slips (new) | 84-100 | 19 A, 1 B | 69:33-73:07 | 82-96 |
| test_07 no holds | 87-93 | 13 A, 7 B | 70:36-72:47 | 80-86 |
| test_06 decent | 70-75 | 20 C | 74:38-77:23 | 68-73 |
| test_12 three slips (new) | 61-75 | 18 C, 2 D | 78:04-82:00 | 59-71 |
| test_10 real beginner (new) | 44-51 | 20 F | 84:52-88:13 | 42-49 |
| test_01 / test_02 old novices | 15-25 | F | | |

What it shows:
- The careful plan costs 7-10 more paid hours a night than the best plan and still gets 100.
  The loose target plus the bonus (+10 cap) covers it.
- One extra slip can cost about 27 points: test_11 (two slips) is an A; test_12 adds one
  trailer grab, which makes a driver wait, two stores land late, three major problems: C/D.
- So B is hard to land. Grades go A, or C and below.

## Suggestions (for discussion)

1. **Set the target from the best of many searches** (20 seeds), then **add a delay allowance**
   (about 5%). For Night 1 that's 60:26 + 5% = about 63:30.
2. With that target, the careful plan (72 paid hours) would be about 14% over: it would lose
   5 cost points and drop to the low 90s. The expert plan would stay near 100.
3. **Soften the late-delivery cascade** or the bonus: e.g. late delivery -3 instead of -5, or
   let bonus fill only half of what was lost. Either would put more players in the B range.
4. Run the sweep again after any change: `dotnet run --project src/TruckDispatch.Cli -- sweep 20`
   in the Truck_Dispatch repo (about 10 seconds for every plan).

## New test plans (inputs/)
- `test_10_beginner.txt`: a real first-timer on tonight's orders (everyone at 7 PM, whole stores
  per driver, cold right after dry, frozen on a COOL reefer, shared trailers, Mill Road guessed).
- `test_11_two_slips.txt`, `test_12_three_slips.txt`: a solid player with two / three slips.
- `pops_plan_best_of_20.txt`: the cheapest clean plan the search has found (60:26).

## Decided (Wayne, 2026-12-05, later)
- Target 63:30 (best of 20 + 5%) and the bonus can't give back cost points. Both in night_01.json
  (Python and C#), golden reports redone. See goals_and_scoring.md "Target set".
- Late-delivery penalty checked at -5/-4/-3/-2: moves the C/D plans only 1-2 points. Still -5.
