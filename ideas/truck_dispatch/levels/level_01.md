# Level 1: Assistant Transportation Supervisor

Details that belong only to level 1. Game-wide rules go in the topic files (boards.md,
goals_and_scoring.md, etc.); this file points to them.

## Scope (from levels.md ladder, placeholders)
- 2 warehouses, ~10 stores.
- Trainer: full guidance, free.

## Player's jobs (jobs_by_level.md)
- [decided] Loading, routing, delivery windows.
- Everything else is handled by the trainer in the background and is not graded.

## Open questions
- [decided] Shift: mostly nights, ~12-14 game hours, about 20-30 real minutes at 1x (shift_flow.md).
- [decided] Weekly review (6 nights, Mon-Sat); 2 good reviews to promote (goals_and_scoring.md).
- [decided] What a good level 1 shift looks like: see Scorecard below.

## Shift opening (Claude suggestion, Wayne approved 2026-12-03)
What a level 1 player sees at the start of the night, in order (step 1 is now part of the
pre-order desk, screens/01_pre_order_desk.md):
1. Trainer's note (~6 PM): a short memo in the trainer's voice (Pops, Marge, or Dale by
   difficulty; levels.md), e.g. "Store A107 has a big produce order tonight. Store 3's dock crew is slow, give them extra time."
2. Tonight's orders: each store's order by zone (dry, cooler, frozen) in pallets, with its
   delivery window and receiving capacity.
3. Fleet board: tonight's tractors, trailers, and drivers (name, number, five ratings).
   Maintenance is already handled by the trainer at level 1. Matching drivers to routes is part
   of the plan (fast unloader to the big store, hard-on-equipment driver off the long run).
4. The map: stores, warehouses, fleet center, drive times on the roads.
5. Trainer's suggested plan (level 1 only): a rough count of trucks and runs needed tonight.
Then the player builds loads and routes with the clock stopped, presses start, and the night runs.

## Scorecard (Claude suggestion, Wayne approved 2026-12-03; add more later as needed)
Only loading, routing, and delivery windows are graded at level 1.

| Measure | Good night |
|---|---|
| On-time deliveries | Every store inside its window; no store opens short |
| Trucks and runs used | At or under the trainer's suggested plan |
| Overtime | Little or none |
| Load mistakes | No frozen on a dry trailer, no last stop's freight blocking the door |
| Dock waits | Trucks not stacked up at a one-dock store |

- The after-shift report shows each measure against par, plus one trainer comment
  (e.g. "Nice job holding Store 7 for the late produce truck.").

## Starting numbers (Claude suggestion, Wayne approved 2026-12-03; change later as needed)
Numbers live in data/*.csv (open in Excel). Normal difficulty:
- 2 warehouses: grocery (dry) and perishables (produce, dairy, meat, frozen). A store can get
  one multi-temp trailer loaded at both, or two separate trucks.
- 10 stores, all one dock: 4 close (10-20 min), 4 middle (30-45 min), 2 far (60-80 min).
  Store D104 day-window only (noise rule); store C110 no night crew before 10 PM; store C102 slow
  dock crew. ~14 loads a night (1-2 per store).
- 7 drivers, 8 tractors (one spare for shop days), 14 trailers (8 dry vans, 3 reefers,
  3 multi-temp reefers). Warehouse preloads the next trailer while trucks are out.
- Loading doors: grocery 4, perishables 3. Crew panel on the warehouse board (view only at L1).
- Difficulty changes the numbers too: novice 8 drivers and fewer surprises; expert 6 drivers
  and more varied drive times.

## Trainers
- [decided] Pops C. (novice), Marge K. (normal), Dale P. (expert); see levels.md.

## Next steps (Wayne, 2026-12-03)
- [decided] Once all level 1 items are done (last one: the three trainer characters), work on
  the screens the players see during game play.
