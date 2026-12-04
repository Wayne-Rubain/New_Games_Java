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
