# Goals and scoring

Nothing settled yet.

Open questions:
- What counts as winning a shift / a level?
- What gets you promoted (see levels.md)?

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

## Performance reviews (Wayne, 2026-12-03)
- [decided] There is a performance review (from research #2). Store complaints are part of it,
  along with a long list of other things.
- [idea] The review uses weighted performance metrics. Which metrics, and their weights, to be
  worked out.
