# Trucks and drivers

## Trucks
- [idea] Limited trucks, each with a capacity limit.
- [idea] Refrigerated trucks needed for some loads.
- [idea] Trade-off: a full truck saves trips but risks late deliveries.

## Drivers
- [decided] Drivers are named characters, each with a driver number. (Wayne, 2026-12-03)
- [decided] Boards track drivers by number for status; truck boards show the driver's name and
  number. (Wayne, 2026-12-03)
- [decided] Five driver ratings (Claude suggestion, Wayne approved 2026-12-03):

| Rating | What it affects |
|---|---|
| Driving speed | Travel time (fast, average, slow) |
| Unload speed | Time at the store; matters at every live unload (drivers unload their own trucks) |
| Reliability | Call-ins, lateness, coffee-stop habits |
| Equipment care | Hard on trucks = more flats and breakdowns |
| Route knowledge | Gets faster on routes he runs often |

- [idea] (Claude) At level 1 ratings show as plain words ("Fast", "Slow unloader", "Hard on
  equipment") and the trainer adds color ("Earl's slow, but he's never broken a truck in 20
  years").
- [maybe] (Claude) Driver hours limits.

## Fleet capacity and overtime (Wayne, 2026-12-03)
- [idea] Orders from the warehouses can be more than the fleet can carry in a normal shift.
  When that happens, extra runs (overtime) are used.
- [idea] Overtime has a real cost (Claude suggestion, Wayne approved 2026-12-03):
  - Time-and-a-half pay.
  - Drivers have hour limits.
  - Last resort: hire an outside carrier at a higher price.

## Load types (Claude suggestion, Wayne approved 2026-12-03)
- [idea] Dry, refrigerated (dairy, produce), and frozen loads.
- [idea] Only some trucks can carry cold loads, which gives the refrigerated trucks a purpose.

## Backhauls (Claude suggestion, Wayne approved 2026-12-03)
- [idea] Trucks coming back pick up empty pallets, returns, or a vendor pickup, so a return
  trip is worth something.

## Driving limits (from research #7, Wayne decided 2026-12-03)
- [decided] Drivers have driving limits: 10 hours of driving within a 15-hour on-duty day
  (the 1980s rule). The best plan the game grades against has to respect them too.
- [decided] Off-duty time is not tracked; no need to worry about it.

## Fleet size: tractors, trailers, drivers (Wayne, 2026-12-03; to discuss)
- [idea] The number of tractors and trailers has to be decided.
- [idea] More tractors than drivers, so some can be in maintenance.
- [idea] More trailers than tractors (dropped trailers sit at stores; see stores_and_warehouses.md).
- [idea] Tractors, trailers, and maybe a standby driver are all part of the player's budget.

## Maintenance and tires (Wayne, 2026-12-03; to discuss)
- [idea] Rotate tractors through maintenance.
- [idea] Tire schedule for tractors and trailers, to minimize downtime from flats.
- [idea] The player tweaks the schedules. Changing tires / doing maintenance too often kills
  the budget.
- [idea] The game gives a recommended range before tires need changing. Tractors and
  trailers have different numbers.
- [decided] Wear is counted in miles behind the scenes; the truck board shows "trips left".
  (Wayne, 2026-12-03)
- [idea] Going past the range raises the chance of a flat, more the further past it you go.
- [idea] Same for breakdowns: going past the recommended maintenance interval raises the
  chance of a breakdown.

## Reefer trailers (Wayne, 2026-12-03)
- [decided] Reefer (refrigerated) trailers should always have their tires changed on
  schedule, never late.
- [decided] The reefer unit on the trailer needs its own maintenance schedule too, also never late.
- [maybe] (Claude) The stakes are higher: a reefer flat or reefer-unit failure can spoil a
  cold load, not just delay it.

## Trailer types (from research_2026-12-03_loads_and_hours.md, Wayne approved 2026-12-03)
- [decided] Three trailer types: dry van, single-temp reefer, multi-temp reefer.
- [decided] Multi-temp reefers have movable bulkheads: frozen in the nose (nearest the reefer
  unit), chilled/produce in the middle, dry at the rear. Where the bulkheads go sets how many
  pallets fit in each zone.
- [decided] Dry goods ride on reefers (not produce on dry vans; a dry van has no temperature
  control).
- [decided] Load order matters: the rear zone comes off first, so the last stop's frozen sits in
  the nose.

## Trainer nickname to replace "Pops" (Wayne, 2026-12-05; not picked yet)
- [maybe] Wayne wants to rename Pops: "Pops" points at age (ageism). He wants a name showing
  experience and trust. **Shortlist: Coach, Doc, Skip, Wheels** (Wayne liked) **+ Clutch,
  Highball, Gears** (Claude's picks from the truck/transportation batch). Avoid: Chief, Sarge,
  Radar, Boss. When he picks, rename everywhere (code, screens, reports, notes, "Pops' plan").

## Driver nicknames: list saved for later (Claude, 2026-12-03; Wayne will come back to it)
- [maybe] For now no driver has a nickname (only the trainer Pops). Positive nicknames only.
- Fast drivers: Hotshot, Lightning, Road Runner, Jet, Wheels
- Fast unloaders: Hustle, Quick Draw, Forklift, Turbo
- Reliable / always on time: Clockwork, Steady Eddie (if named Eddie), Old Faithful, Rock,
  Iron Man (never misses a shift)
- Easy on equipment: Gentle Ben, Mr. Clean, Showroom
- Knows every route: Compass, Road Map, Navigator, Shortcut
- Veteran / all-around best: Captain, Big Dog, Legend
- Avoid: Boss Hog (too close to a TV character), Smokey (CB slang for police)
- Claude's top picks: Hotshot (fastest), Clockwork (most reliable), Compass (knows routes);
  the nickname doubles as a hint on the fleet board.
- Dottie S. (D16) was upgraded to the best all-around driver (fast/fast) when "Ace" was tried;
  stats kept, nickname removed.

## Driver pay and schedules (Wayne, 2026-12-04; from research_2026-12-04_driver_hours.md)
- [decided] 8-hour guarantee: a driver who reports is paid at least 8 hours.
- [decided] Overtime at time-and-a-half (1.5x) for hours past 8 in a night.
- [changed] No seniority: the dispatcher sets each driver's start time. Narrowed 2026-12-04: start
  times are a weekly schedule (see "Driver start times" below). Still no seniority.
- [decided] No Saturday premium: every night of the Monday-Saturday week pays the same.
- [decided] Drivers unload their own trucks (live unload, Safeway style), and drop trailers are
  allowed too (Giant style) at the multi-dock stores (see stores_and_warehouses.md).
- Ties to the idle rule (goals_and_scoring.md): drivers stay on the clock, so unworked guarantee
  time is idle time. A driver used for 3 hours still costs 8.

## Driver start times: a weekly schedule (Wayne, 2026-12-04)
- [decided] The player has limited control over start times. Drivers are union, so they keep a
  set schedule for at least a week. (Game time is accelerated; in real life it would be more
  like a month or more.)
- [decided] Drivers start inside a set window and can be staggered within it: about a 2-hour
  window (e.g. 7:40-9:40 PM).
- [decided] One driver may always start late, because of the day store (D104).
- [decided] The start times can be changed "within reason", planned ahead for the next week.

## How the week's start times are set (Wayne, 2026-12-05)
- [decided] Monday's planning sets the week. Monday's orders stand in for the whole week (in real
  life the schedule was posted the night before or the week before). The player sees which
  drivers are available and the start window (2 hours, plus one late starter), and the start times
  chosen are the times each driver reports all week.
- [decided] The start time is its own box (Week schedule tab), with a "Fit starts to Monday's runs"
  button that sets each driver's start just before their first load. (The first run doesn't
  silently decide it.)
- [decided] No changes midweek, for now: drivers keep the start time picked on Monday all week.
- [decided] Tuesday to Saturday: each night opens with yesterday's schedule copied: same drivers,
  runs, stop order, trailers and warehouse, with the pallets refilled from tonight's orders. A
  store that ordered more shows the extra as unassigned; an overloaded run is flagged; a store
  with no order drops off the run. Copy for everyone, or pull up yesterday's runs for one driver.
- [decided] (Wayne, 2026-12-05) Yesterday's routes are only a skeleton to use or change. A smart
  dispatcher knows when to scrap some or all of them; maybe only the start times carry over and
  tonight goes to a whole new list of stores. So each night can start from yesterday's routes or
  from the start times only, and any driver's runs can be cleared with one click.
- [decided] Pops' target for Tuesday to Saturday uses the player's locked start times, so the
  player is graded on what they can still change. Monday is where start times are judged.
- [decided] The end-of-week review shows what the start times cost (overtime, idle) next to what
  Pops would have picked, so Monday's choice visibly matters.
- [decided] One replacement driver: when a driver calls in midweek, the replacement starts 2 hours
  after the missing driver's start, with a full clock (8 hours guaranteed, full driving hours).
- [Wayne 12/6] Calling the relief in is the **planner's choice**, not automatic. A call-in night opens
  one short (the missing driver's runs go back on the pile); the CALL-IN banner offers "Call Otis in"
  or "Run short". Pops' target is the cheaper of the two. Why: Pops' plan both ways for week 1
  (CLI `relief`) found one short clean on every night, and Otis (8 hours paid at least, 2 hours late)
  usually cost 4-8 more paid hours, so automatic relief took the decision away.
- [built 12/6] The relief driver is **Otis M. (D19)**, on the roster only when called in. Runs the
  missing driver had move to Otis with their times taken off (he starts 2 hours later, so the old
  times rarely fit); the next night they go back. Lonnie's
  Monday call-in (Night 1) has no relief, as Night 1 was tuned that way, and Lonnie is back
  Tuesday with the start time from the sign-in sheet (8:10P). Call-in odds a night, Tuesday to
  Saturday: shaky driver 10%, average 4%, solid 1.5% (at most one a night); expert doubles them.
  Week 1 on normal has one: Ray on Wednesday. Expert week 1 has three.
- Simulator: flags a plan whose start times break the 2-hour window (more than one late starter).
