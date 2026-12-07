# Warehouse side: are we modeling the right thing? (Claude deep dive, 2026-12-06)

Wayne asked (12/6) whether the warehouse crew plan (manager names, crew moves) is the right
approach. Public sources on 1980s night operations are thin; what they agree on is below, with
the game's current model and a recommendation. Nothing here is decided yet.

## What the sources say
- **Order selection is the warehouse's big job.** Picking is "more than half of the direct labor
  hours in a typical grocery distribution operation" (MWPVL, a_day_in_the_life).
- **1970s-80s DCs were conventional or pick-to-belt.** Conventional: a selector walks the aisles
  with a (double) pallet jack building a store's pallets, about **175-200 cases an hour**; pallets
  are wrapped and loaded on the truck (MWPVL grocery_automation; OSHA grocery warehousing eTool).
  Chains automated in the late 70s/80s because of union labor costs and inflation; Giant Food's
  Landover DC ran an Ordermatic picking 5,000 cases/hour for 150 stores (about 26 selectors' work).
- **Picking runs to the truck schedule.** Orders are released in waves "to satisfy the required
  shipping schedule"; waves can be organized by route or dock, sized by the number of loading
  doors (wave-picking papers; VTEX grocery logistics).
- **Pallets are staged at the door in reverse stop sequence** before loading (MWPVL).
- **When the warehouse falls behind, the load is late or short.** If pick slots aren't
  replenished in time, "the order would be short shipped" (MWPVL on the Ordermatic). A 1970s
  USDA order-assembly study lists "waiting for selector trucks" among delays.
- **Mistakes are real but small:** about 10 wrong cases per 10,000 shipped (conventional).
- Not found: 1980s shift times, how dispatch and the warehouse talked, door counts or trailer load
  times in a conventional DC. Our numbers stay playtest numbers.

## The game today
- A load can start at its door from 6:30 PM; loading takes a flat 30 minutes; a load waits only
  for a free door (4 at GW, 3 at PW). The C102 late order is "ready 11:00P" (picked last).
- So the warehouse never runs out of picked freight: ask for 7 loads at 7 PM and you get them.

## Recommendation
1. **Model the warehouse as picking capacity, not loaders.** Each warehouse picks so many pallets
   an hour, in the order your plan's leave times ask for. A plan that wants every truck out at
   7 PM finds loads not ready ("A109 load ready 8:10P, 40 min late"); a plan spread across the night
   loads on time. This is the real dispatcher/warehouse tension, and it makes the start-time
   decisions matter more. (Rough sizing, an estimate: a mixed store pallet is roughly 40-70 cases,
   so a selector builds about 3 pallets an hour; a ~480-pallet night needs ~150-170 selector-hours,
   about 20 selectors over an 8-hour shift.)
2. **Put the two managers on the halves of the night** (shift change at midnight, as approved
   12/3). The better manager's half picks faster with fewer mistakes (wrong/missing cases show up
   as store complaints). The weaker one sometimes doesn't stage in stop order unless reminded
   (already decided 12/3). Names go on the warehouse board with "picking A107 now, 6 loads ahead".
3. **"Crew moves" for level 1 = pick order, not people.** The real lever a dispatcher had was
   asking the warehouse to pick a load first ("I need Valley Junction out first"). That matches
   the approved idea that the player decides loading order. Moving selectors between GW and PW,
   warehouse overtime and holiday extra hands stay at about level 5 (approved 12/3).
4. Cost: about 1.5-2 days. Every night's results change, so Pops' targets, the golden test
   reports and the Python sim (sim_night.py must match) are all redone.

## Sources
- https://www.mwpvl.com/html/a_day_in_the_life.html
- https://www.mwpvl.com/html/grocery_automation.html
- https://www.osha.gov/etools/grocery-warehousing
- https://www.mdpi.com/2076-3417/10/22/8050 (wave planning)
- https://help.vtex.com/en/docs/tutorials/logistics-in-the-grocery-segment-supermarkets
- https://ageconsearch.umn.edu/record/312121/files/mrr1113.pdf (USDA order assembly study)

## Decision (Wayne, 2026-12-06)
- [decided for now] Option 1: the warehouse stays as it is (loads always ready; the board shows doors and the yard). Revisit after more play. Claude's pick for later was option 2: behind-the-scenes surprises handled like road delays, manager names as flavor, no stop-order reminders. The full picking model is shelved: fun and ease of play over realism.
