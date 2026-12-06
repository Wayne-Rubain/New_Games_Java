# Goals and scoring

Nothing settled yet.

Open questions:
- What counts as winning a shift / a level?
- What gets you promoted (see levels.md)?

## Winning and losing the game (Wayne, 2026-12-03)
- [decided] The game needs a clear way to win and a clear way to fail. (Details to be worked out.)
- [idea] Winning path: get promoted to the manager level above your current position
  (see levels.md, upper management).

Win and fail options (Claude suggestions, Wayne approved all for now, 2026-12-03):

Winning
- [decided] Reach the top job (for example, Director of Distribution for the division) and pass
  one full year of reviews in it. That ends the career with a final career report.
- [decided] Career report / retirement score: a 1980s-style farewell scoring the whole run
  (best shift, worst disaster, how many stores trusted you), so players replay to beat it.
- [decided] Endless mode after the win: the region keeps growing for players who want more.

Failing
- [decided] Warning, probation, fired: one bad review = written warning; a second = probation;
  still under the bar at the next review = fired, game over, career report shows how far you got.
- [decided] Demotion first at upper levels: a bad run there drops you one level instead of ending
  the game; fired only if you also fail at the lower level.
- [decided] Rare instant firing for big blowups (losing a store account, a spoiled reefer load
  that makes the news). Only for things the player saw coming and ignored, never pure bad luck.
- [decided] At the top level, your managers' failures count against you: hire a weak warehouse
  manager and leave them in place, and their misses show up in your review.

## Graded against the optimal plan (Wayne, 2026-12-03)
- [idea] The game (AI) works out the optimal time and material for the day's orders: trucks,
  runs, overtime.
- [idea] The player is graded on how they did against that optimal plan.
- [idea] Early levels give a rough estimate of the optimal resources up front (see levels.md).
- [idea] Breakdowns are factored into the times used for grading, so the optimal plan is not
  built on luck the player couldn't see. This is also how the player's handling of the service
  fleet gets graded. (Wayne, 2026-12-03, answering Claude's point that the optimal plan should
  only use what the player could know.)
- [idea] Trainer help: free when the trainer offers it at beginner level. When the player asks
  for help, it costs a small penalty at lower levels, growing at higher levels (see levels.md).
  (Wayne, 2026-12-03)

## Par and the after-shift report (Claude suggestion, Wayne approved 2026-12-03)
- [idea] Score against a target, like par in golf, not against perfect. Landing within a few
  percent of the optimal plan earns full marks.
- [idea] After each shift, show where the gap from the optimal plan came from: overtime hours,
  trucks running empty, late deliveries, trucks waiting at docks or doors. Keeps the player
  learning after the trainer's help fades.
- [decided] Shift replay on a timeline after each shift, alongside the report card, so the
  player can see where trucks stacked up and where time was lost. (from research #9, Wayne
  decided 2026-12-03; like Hearts_2's replay)

## Reward thinking ahead (Wayne, 2026-12-03)
- [decided] The game should reward players who think ahead. Example: keeping a truck that's
  due for maintenance on short routes so service times stay short if it breaks down.
- [idea] More thinking-ahead situations (Claude suggestions, Wayne approved 2026-12-03):
  1. Pre-position a spare trailer at a one-dock store before a busy day, so the first truck
     swaps instead of waiting.
  2. Give the weaker warehouse manager the stop-order reminder before his shift, not after
     the first bad load goes out.
  3. Do tire changes and maintenance the week before a holiday rush, so nothing is due
     during it.
  4. Snow in the forecast: send the far stores' loads out early, before the roads go bad.
  5. Save driver hours: don't burn a driver's 10 hours on a long morning run when you'll need
     them for a late priority load.
  6. Park the tow truck centrally, so it reaches any breakdown faster.
  7. Put cold loads on the best-maintained reefer trailers and most reliable drivers.
  8. Plan which truck picks up a trailer with returns, so it lines up with a trip already
     going back to the warehouse.
  9. Plan for a truck that picks up an empty trailer to go do pickups (returns, empties)
     from stores. (Wayne, 2026-12-03)
- [idea] The after-shift report card calls out good thinking-ahead moves by name, e.g. "Good
  call: Truck 7 broke down 2 miles from the distro, service there in 10 minutes." (Claude
  suggestion, Wayne approved 2026-12-03)
- [decided] Answering requests in the In box before they turn into problems (ignored requests
  come back later; see jobs_by_level.md). (Claude suggestion, Wayne approved 2026-12-03)

## Trainer jobs and new jobs (Wayne, 2026-12-03)
- [decided] Jobs the trainer is still handling do NOT count in the player's grade.
- [decided] When a job becomes the player's, it is phased into the scoring gradually: a lighter
  weight for the first shift or two, then the full weight. (Claude suggestion, Wayne approved)
  How many shifts and how light, to be worked out.

## Performance reviews (Wayne, 2026-12-03)
- [decided] There is a performance review (from research #2). Store complaints are part of it,
  along with a long list of other things.
- [idea] The review uses weighted performance metrics. Which metrics, and their weights, to be
  worked out.
- [decided] The weights change as the player moves up. (Wayne, 2026-12-03) Example (Claude):
  a new manager is judged mostly on getting loads there on time; a senior manager more on cost.

### Draft review metrics (Claude draft, 2026-12-03; Wayne: save it, needs more discussion)
Weights are a starting point only.

| Metric | What it measures | Draft weight |
|---|---|---|
| On-time deliveries | % of deliveries inside the store's window | 20 |
| Cost vs best plan | Total cost vs the game's best plan for the same days | 15 |
| Overtime and outside carriers | Hours and money beyond the normal shift | 10 |
| Store complaints and trust | Complaints filed, full stores, average store trust | 15 |
| Equipment care | Tires and maintenance on schedule; reefer lates count double | 10 |
| Breakdowns and flats | How many, and how long trucks were out of service | 5 |
| Priority loads | Priority loads delivered on time | 10 |
| Dock waits | Time trucks spent stacked up at stores or the distro | 5 |
| Empty miles | Miles driven with nothing on board (pickups/backhauls help) | 5 |
| Driver limits | Times a driver went over their driving hours | 5 |

Open questions:
1. How exactly do the weights shift at each level?
2. Are some things automatic write-ups no matter what (e.g. a late reefer tire change, a
   driver over hours)?
3. How does the boss present the review: letter grade, score out of 100, or a written review
   in the boss's voice naming the best and worst moves?

## Review schedule and time compression (Claude suggestion, Wayne approved 2026-12-03; starting point, adjust as needed)
- [decided] A game week is Monday-Saturday, 6 nights (matches Safeway's 1984 Mon-Sat cycle).
- [decided] A performance review at the end of each week (~2.5 hours of play at 1x).
- [decided] Good reviews needed to promote grow with level:

| Levels | Good reviews to promote | Rough play time per level |
|---|---|---|
| 1-3 | 2 | ~5 hours |
| 4-7 | 3 | ~7-8 hours |
| 8-10 | 4 | longer (see time compression) |

- [decided] Time compresses as you move up: through level 7 a turn is one night of dispatching;
  at director levels 8-10 a turn is one week (plans, budgets, sites, not routing trucks).
- [decided] A year at level 10 = 52 weekly turns with quarterly reviews (4 reviews). Passing that
  year wins the game.
- [decided] Whole game roughly 50-60 hours.

## Level scorecards
- [decided] Level 1 scorecard: levels/level_01.md. Each level gets its own short scorecard
  covering only the jobs that are the player's at that level. (Wayne approved 2026-12-03)

## Late store orders and grading (Wayne, 2026-12-03)
- [decided] Called the store + the order was picked last (2026-12-04 rule): a missed window is
  not the player's fault.
- [decided] Never called: the miss counts against the player.

## Warm dock: cold landing too early (Claude suggestion, Wayne approved 2026-12-04)
- [decided] A sliding scale, not a hard line at midnight. Cold landing up to 15 minutes before
  midnight is fine (grace period). Earlier than that, it counts against the player, more the
  earlier it lands and the more pallets go over the store's cooler/freezer room
  (measured in pallet-hours). Pallets that fit in the store's cooler/freezer room are always fine.
- [decided] While planning, runs that land within 15 minutes of a line (midnight for cold, a
  window closing, the 7 AM opening) are marked TIGHT, using the average times.

## Idle time on the clock (Wayne, 2026-12-04)
- [decided] Drivers are not sent home and called back; once on the clock they stay on it.
- [decided] Idle time counts against the player. There is an allowable amount; anything over it
  is bad for the dispatcher. (Playtest number: 1 hour per driver per night.)

## Night load and driver hours target (Wayne, 2026-12-04)
- [decided] Store loads are sized so the night's work comes to 90% to 120% of the drivers'
  8-hour (guaranteed) time. Some nights need overtime.
- [decided] The player is judged on how close they get to that number.
- [decided] Under 100% (a light night): the player is fine using drivers up to 100% of their
  8 hours, since the drivers get paid that anyway. A light night is a good time to give newer
  drivers experience, e.g. sending them to the farthest stores (builds route knowledge).
- [decided] Idle time is only an issue when a driver is into overtime (over the 8 hours). Idle
  inside the 8 guaranteed hours is not held against the player. (Wayne, 2026-12-04; replaces
  the earlier "idle over an allowance" wording: the allowance now applies only on overtime.)
- [decided] The driver count is fixed (the roster), and every driver is guaranteed 8 hours,
  used or not. The game makes sure there's enough freight going to the stores. (Wayne, 2026-12-04)
- [decided] Night 1 fix: more freight, same 7 drivers. Orders scaled x1.6 (about 24 loads,
  ~52 hours of work = ~92% by the simulator's estimate). (Wayne chose option 2, 2026-12-04)

## Small flags (Wayne, 2026-12-04)
- [decided] Small problems (a short dock wait, a few minutes over the idle allowance, a truck
  leaving a little late) are always shown to the player. Whether each one hurts the score is
  decided later; some may fall below the bar (too small to count).

## Idle drivers who could have covered overtime (Wayne, 2026-12-04)
- [decided] Special case: drivers sitting idle (inside their paid 8 hours) who could have covered
  runs that put other drivers into overtime.
- [decided] It has to be studied to make sure it was the player's fault. Slight overtime is no
  problem; a big mistake by the player gets docked.
- [idea] (Claude, how the simulator does it now) Fault is judged on the plan, using average
  times (what the player could see while planning). Extra overtime that only shows up from the
  night's delays is not the player's fault. A run counts as coverable when another driver was
  idle for that whole run, it fits inside his 8 hours, and he'd still be under 8 worked hours.
  Slight = under 30 minutes for the night (playtest number). Tested in test_05_idle_could_cover.
- [maybe] (Claude) Not covered yet: a run that could have been MOVED to an earlier or later time
  for the idle driver (store windows and cold rules permitting). Harder to judge fairly; to study.

## Scoring chart, level 1 (Claude draft from the decisions so far, 2026-12-04)
| # | What we score | How it's measured | Status |
|---|---|---|---|
| 1 | Stores short or missed | Pallets ordered vs delivered, by zone | Scored |
| 2 | Late deliveries | Unload starts after the window closes, or runs past 7 AM | Scored |
| 3 | Load mistakes | Wrong trailer for the freight; too many pallets | Scored |
| 4 | Extra freight refused | Our extra beyond the store's room | Scored |
| 5 | Mill Road (late order) | Never called = your fault; called = store's fault | Scored |
| 6 | Hours vs target | Work vs drivers' 8-hr time (target 90-120%) | Scored |
| 7 | Overtime | Hours past 8, paid at 1.5x | Scored |
| 8 | Idle on overtime | Idle over the allowance, only for drivers in overtime | Scored |
| 9 | OT an idle driver could cover | On the plan; slight OK, big = docked | Scored |
| 10 | Warm dock | Pallet-hours of cold landing early, beyond store room | Scored |
| 11 | Driver hour limits | Over 10 hrs driving or 15 on duty | Scored (likely a write-up) |
| 12 | Dock waits | Truck waiting at a one-dock store | Shown, bar TBD |
| 13 | Door waits | Truck waiting for a loading door | Shown, bar TBD |
| 14 | Early arrivals | Waiting 15+ min for a window to open | Shown, bar TBD |
| 15 | Over receiving room | Too many pallets before the 10 PM crew | Shown, bar TBD |
| 16 | Missed leave times | Left 15+ min after the planned time | Shown, bar TBD |
| 17 | Double booking | Tractor or trailer still out when needed | Shown, bar TBD |
| 18 | TIGHT runs | Within 15 min of a deadline or trailer return | Warning only |
- Still to decide: the bar for items 12-17, the weights, and how the grade is shown.

## Scoring bars (Wayne, 2026-12-04)
- [decided] We don't have to copy what Safeway did; we need good rules for our game. The
  proposed bars (research_2026-12-04_scoring_bars.md) are OK as starting values:

| Item | Free up to | Minor | Major |
|---|---|---|---|
| Dock waits | 20 min | 20-45 min | over 45 |
| Door waits | 15 min | 15-30 min | over 30 |
| Early arrivals | 30 min | 30-90 min | over 90 |
| Over receiving room | 2 pallets | 3-5 | 6+ |
| Truck left late (missed leave time) | 30 min | 30-60 min | over 60 |
| Double booking | 15 min | 15-60 min | over 60 |

- [decided] Each problem is judged separately (per event), not as a total for the night.
- [decided] (from the proposal) Judged on the plan at average times; a problem that only came
  from the night's delays gets double the free amount.
- How much a minor or major costs: still to decide (the weights).

## Night grade: points, letter, Pops (Claude draft 2026-12-04; weights NOT decided yet)
- [decided for now] 100 points in five buckets at level 1: Stores served 40, Cost 25, Freight
  care 15, Smooth night 10 (the barred items), Rules 10 (driver hour limits). A bucket can't go
  below 0. (Wayne 2026-12-04: yes; still fine tuning)
- [maybe] Deductions: short store -4, missed store -10, late delivery -5, Mill Road never called
  -5, load mistake -3, warm dock -1 per 5 pallet-hours, extra freight refused -1, barred item
  minor -1 / major -3, driver over hours -5 + write-up, idle on overtime -1 per driver, overtime
  an idle driver could cover -1 per 15 min (over the 30-min slight), paid hours within 5% of par
  free then -1 per 2% over.
- [maybe] Shown as score + letter (A 90+, B 80s, C 70s, D 60s, F under 60) + Pops' comment.
- [decided] The cost goal (target) is calculated from the night: store orders, number of
  drivers, etc. (Wayne 2026-12-04). The simulator's stand-in for now: 8 hrs x roster + overtime
  (1.5x) for 120% of the estimated work.
- [decided] How the cost goal is built (Claude suggestion, Wayne approved 2026-12-04):
  1. The work: each store's loads, drive out and back, unload time.
  2. The 8 guaranteed hours for every driver on the roster.
  3. The fixed limits: loading doors, trailer types, cold landing after midnight.
  4. The unavoidable overtime: whatever the work and those limits force past the 8 hours.
  The result is "Pops' plan", the target the player is graded against.
- [maybe] Weekly review = average of the 6 nights; good review = B or better; under C = warning.
  TO DISCUSS (Wayne 2026-12-04): whether the worst night counts double, and whether a good review
  is B or tougher.

## Bonus points (Wayne approved 2026-12-04)
- [decided] Bonus points can offset some things that went bad. Bonus items:
  clean sweep (every store complete and on time) +3; beat Pops' plan on paid hours +1 per 2%
  under (max +5); no overtime on a heavy night +2; late order handled (called, delivered in its
  window) +2; all cold landed in the ideal window +2; light night used to train a newer driver on
  a far run +1 per run (max +2); thinking-ahead moves named on the report card +1 to +3 each;
  handling a night event well +1 to +3 each.
- [decided] Bonus is capped at +10 a night.
- [decided] Bonus can't cancel automatic write-ups (driver over hours) or a store missed
  completely.
- [decided] (Wayne, 2026-12-05) Bonus can't give back cost points either. A safe but costly
  plan now grades a low A (careful plan 93-95) instead of 100.
- [decided] The night grade is capped at 100; bonus above that is kept as EXTRA CREDIT toward the
  career report and best-night records (option B: better game play).

## Grade weight changes after the grading test runs (Wayne, 2026-12-04)
- [decided] Cold landing early costs more: -1 per 2 pallet-hours (was per 5).
- [decided] Smooth night bucket raised to 15 points.
- [maybe] (Claude, to keep the total at 100) Rules bucket lowered from 10 to 5; a driver over his
  hours still gets the automatic write-up, which bonus can't cancel. Wayne to confirm.
- Buckets now: Stores served 40, Cost 25, Freight care 15, Smooth night 15, Rules 5.
- Re-run (20 nights each): careful 100 A; no holds 84-90 A/B; decent 66-71 C/D; novices F.

## To think about: rewarding a cheaper plan (Wayne, 2026-12-04)
- Test 9 (expert) saves about 5 paid hours a night over the careful plan but is tighter, so its
  grade swings 88-100 while the careful plan always gets 100. Two options to think about:
  1. Cost bucket gives points for coming in under the target, not only takes them for going over.
  2. Start the "beat the target" bonus sooner.

## Weekly goals from upper management (Wayne, 2026-12-05)
- [decided] Every week the player gets goals from upper management, so there is always something
  changing. The memo includes:
  1. Store changes for the week (new hours, remodels, new stores; ties to the week's notice in
     shift_flow.md).
  2. Performance items that need tightening up, picked from the player's own results.
- [decided] To start: 2 goals a week from the player's results, plus 1 company goal (Wayne
  2026-12-05, "we will see how this works out").
- [idea] When the player becomes the district manager, they write the weekly goals for the
  managers below them (Wayne 2026-12-05; see levels.md, Upper management level).
- Claude suggestions, nothing below decided:
  - [maybe] Arrives as a memo before Monday's shift (In box, screen 10), from the distribution
    manager (character to name later).
  - [maybe] How the goals are picked: rank last week's lost points by scorecard item, take the
    top 2 as goals ("Dock waits: no more than 3 minor all week"; "Overtime under 8:00 a night").
  - [maybe] One more goal from the company, not from the player: a cost push, a holiday week, a
    new store opening. Keeps it changing even for a player doing everything well.
  - [maybe] A player with no weak spots gets stretch goals ("beat Pops' plan by 3% on 4 nights").
  - [maybe] Week 1 at level 1: Pops writes the goals, easy ones, to teach how goals work.
  - [maybe] Every goal is something the scorecard already measures, so the game can check it
    and the week-so-far screen (9c) can show progress: "Dock waits: 2 of 3 used".
  - [maybe] Met goals add to the weekly review; missed goals are noted and come back next week.
    The same goal missed 2-3 weeks in a row becomes a warning.
- To discuss: how much a met goal is worth on the weekly review, how many goals a week (2-3?),
  and whether goals count toward promotion.

## Pops' plan built (Claude, 2026-12-05; best guess, to discuss)
- playtests/sim/pops_plan.py builds Night 1 plans by the rules (24 loads; start window + one late
  starter; cold after midnight; late order picked last; drops only full trailers at one-load
  stores), tries thousands of variations in the simulator on average times, nudges start times,
  and keeps the cheapest clean plan (all stores complete, on time, no warm dock, no driver over
  hours, no schedule or drop-rule breaks). Result: 69:58 paid hours = the cost goal ("par") for
  Night 1, stored in night_01.json. The plan: inputs/pops_plan_night_01.txt.
- `--also <plan>` lets a known good plan set the target if it beats the computed one.
- How it compares (paid hours on average times): expert hand plan 62:26, drop plan 67:36,
  careful 69:27, Pops' computed plan 69:58. So Pops' plan is a solid, safe plan; an expert can
  beat it (and earns the "beat Pops' plan" bonus). A real solver could set a tighter target later.
- To discuss: par is on average times, but real nights run longer (delays), so even Pops' own
  plan comes in about 4% over on a real night (cost 22-23 of 25). Options: grade cost against the
  plan's average-time hours (what the player planned), or add ~5% to par for normal delays.

## Target set (Wayne, 2026-12-05)
- [decided] The cost target = the best of 20 Pops searches (60:26, seed 13) + 5% for normal
  delays = 63:30 for Night 1 (night_01.json pops_par_minutes 3810; was 69:58 from one search).
- [decided] Bonus can't give back cost points (bonus_covers_cost false).
- Result, 20 nights each: Pops' best 99 A, expert 97 A, drops 95 A, careful 94 A, two slips 94 A,
  no holds 86 B, decent 67 D, three slips 66 D, real beginner 41 F.
- Checked: late delivery -5 vs -4/-3/-2 moves the C/D plans only 1-2 points each; the jump from
  two slips (A) to three slips (D) comes from one slip setting off several items at once (2 late
  stores -10, lost clean-sweep bonus -3, major dock waits -9, extra paid hours -8). Kept at -5
  until Wayne decides.
- [decided] (Wayne, 2026-12-05) Pops' plan has no driver idle on overtime and no overtime an idle
  driver could cover. The search ranks those below real problems (100 per real problem, 1 each).
- Claude, same night: the cheapest clean plan (59:45) had no slack: 2-3 stores late on most real
  nights (avg 89 B). So Pops' plan is now the cheapest clean plan that also holds up on 20 real
  nights (avg grade 95+, no night under 90): 59:59 (best of 60 searches, seed 38), real nights
  avg 97 A. inputs/pops_plan_night_01.txt. Old plans kept as tests: pops_plan_first_69_58,
  pops_plan_best_of_20 (idle on OT), pops_plan_no_slack.
- [decided] (Wayne, 2026-12-05) Keep the target at 63:30 for now (the rule, best + 5%, would give 62:59).

## Night decisions (Wayne, 2026-12-05)
- [decided] Decisions 1 and 2 first: a held-up truck (let it ride / swap / give the run) and a
  worried store calling ("Where's my truck?": pick the ETA or let it ring).
- [decided] Choice results and ETAs are exact for now (estimates maybe later).
- [decided] A store call gone wrong costs 1 point under Smooth night: a wrong ETA (the truck
  comes more than 15 minutes off what you said, early or late) or not picking up. A right ETA
  costs nothing. night_01.json "store_call": 1.
