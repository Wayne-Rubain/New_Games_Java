# Stores and warehouses

## Stores
- [decided] A store can only take one truck at a time per dock. If two arrive together, the
  second one stacks up (waits). That costs time and throws off later ETAs. (2026-12-02)
- [idea] Delays ripple: one late truck makes the next one wait, which misses its window, and so on.
- [decided] Stores can differ: small stores have one dock; bigger stores (opened at later levels)
  may have two docks. (2026-12-02)
- [idea] Stores send orders. Delivery windows (example: dairy before 7 AM).
- [idea] A store can refuse a short load.

## Warehouses
- [idea] Warehouse loads shown on the planning board.
- [idea] New warehouses open as the game progresses (see levels.md).
- [idea] Starting job: a couple of warehouses and about 10 stores (number to be worked out later).

## Delivery times (Wayne, 2026-12-03)
- [idea] Each store has defined allowable delivery times. Most use standard times; a few have
  specialized times.
- [idea] Every now and then a store has to change its normal hours (see events_and_problems.md).

## Times the player is given (Wayne, 2026-12-03)
- [idea] Average time to load a truck at the distro.
- [idea] Time from the distro to each store.
- [idea] Time between stores.
- [idea] Unload time at each store.
  (Numbers go in data/stores.csv and data/travel_times.csv.)

## Priority loads (Wayne, 2026-12-03)
- [idea] One or two priority loads that have to go first or arrive by a set time.

## Loading doors at the distro (Claude suggestion, Wayne approved 2026-12-03)
- [idea] The distro has a limited number of loading doors. One truck per door, same rule as
  the store docks; extra trucks wait (stack up) to be loaded.
- [idea] The player decides the loading order, e.g. load the far-store trucks first so they
  leave early.

## Warehouse managers (Wayne, 2026-12-03)
- [idea] Two warehouse managers, each covering half the day for the warehouse staff.
- [idea] One is better than the other: the better one loads faster with fewer mistakes.
  (First pass, 2026-12-03; Wayne will come back to refine it.)
- [decided] Load in reverse stop order (last stop loaded first) (from research #4, Wayne
  2026-12-03). The weaker manager doesn't always plan loads by delivery stop order. The player
  has to give him reminder instructions; forgetting costs delivery time at the stores.

## Times vary (Claude suggestion, Wayne approved 2026-12-03)
- [idea] The times the player is given are averages; actual times vary.
- [idea] Travel times vary with traffic, e.g. rush hour at certain times of day.
- [idea] Unload times vary by store, e.g. a store with a slow dock crew.
- [idea] Learning which stores and times of day run slow is part of what the player figures
  out once the trainer's estimates stop (see levels.md).

## Store managers as characters (Claude suggestion, Wayne approved 2026-12-03)
- [idea] Each store has a manager character who complains, calls the dispatch office, or
  holds a grudge when deliveries are late (e.g. late twice in a row). Same grudge-memory idea
  as the card games.

## Drop trailers (tractor/trailer swap) (from research #3, Wayne decided 2026-12-03)
- [changed] Drop trailers ONLY at stores with multiple docks. (Wayne, 2026-12-03) Widened
  2026-12-04: drops can work at one-dock stores too (see "Drops at one-dock stores" below).
- [decided] 2 docks is the limit for now; new stores might get 3 (to discuss later).
  (Wayne, 2026-12-03)
- [revived 2026-12-04] One-dock stores: drop at the dock, picked up by the next truck that also drops off.
  (Dropped 2026-12-03: Wayne limited drops to multi-dock stores.)
- [decided] Unload time is part of the truck's time on its route. A drop trailer takes a much
  shorter time at the store than a live unload. (Wayne, 2026-12-03)
- [maybe] (Claude) The swap steps below still apply when a multi-dock store's dock already holds
  a dropped trailer. To confirm.
- [decided] The swap takes time, step by step:
  1. Truck arrives and unhooks (drops) the trailer it brought.
  2. Tractor pulls the trailer that's in the dock out.
  3. Parks that trailer.
  4. Re-hooks the trailer it brought and drops it at the dock.
  5. Hooks up the trailer it pulled out and leaves with it.
- [decided] The trailer picked up isn't always empty: it may have a partial load for another
  store, or returns going back to the warehouse.

## Store pickups (Wayne, 2026-12-03)
- [idea] Stores build up pickup volume (returns, empties, etc.) that has to be hauled back.
- [idea] A truck that picks up an empty trailer at a store can be used to do pickups from
  stores.
- [idea] The store board shows each store's pickup volume and its capacity before it's full.
  This has to be managed: let a store fill up and it becomes a problem.
- [decided] When a store fills up with pickup volume: it hurts that store's trust in you,
  it blocks the store's dock, and it counts as a complaint on your review. (Wayne, 2026-12-03)
- [decided] Stores have a trust level (from research E, Wayne approved 2026-12-03 by using it).

## Mixed loads and store cooler/freezer room (Wayne, 2026-12-03)
- [decided] Dry goods can be mixed with produce on one truck. Stores normally have room for a
  pallet or two in their cooler (and the same in their freezer), so perishables can arrive early
  with the dry load.
- [decided] Each store's cooler and freezer pallet room is shown on the store info screen.
- [decided] At big stores where a trailer can be left (dry or reefer), dropping one helps with
  this.

## Warehouse types (Claude suggestion, Wayne approved 2026-12-03)
- [decided] Separate grocery (dry) and perishables warehouses, as real chains ran them. Level 1
  has one of each, about 10 minutes apart; the fleet center is next to the grocery warehouse.
- [decided] Loading doors at level 1: grocery warehouse 4, perishables warehouse 3. (Wayne approved
  2026-12-03; change later if needed)

## Early drops and store backroom capacity (Wayne, 2026-12-03)
- [decided] Drivers unload their own trucks, so a store can take a delivery (e.g., 8 PM) before
  the night stocking crew arrives.
- [decided] The store's board shows its capacity (how much it can take before it's stocked).
- [decided] If the store's night stocking crew is working, a delivery can exceed that capacity;
  it just takes a little longer to unload.
- [decided] This is documented for the players (rules_for_players.md).

## How store orders come in (Wayne, 2026-12-03)
- [decided] Each store's assistant manager keeps the nightly order on a handheld order device
  (pre-tablet). He puts it in a cradle in the store office, and the warehouse pulls the orders
  from all the cradles at a set time. The device must be in the cradle by then.
- [decided] Bad stores/managers sometimes miss it: device not in the cradle in time, or not fully
  seated. That store's order comes in later than normal.
- [decided] The player must notice which stores have no order in yet and call the store as soon
  as possible.
- [changed] A store whose order was late gets its order dispatched LAST, after all the other
  stores. (Wayne, 2026-12-03) Replaced 2026-12-04: the test runs showed "last truck of the
  night" clashes with day-only stores (D104) and the 7 AM opening.
- [decided] A late order is PICKED LAST: the warehouse picks it after all the on-time orders,
  so its freight is ready at a set time (playtest number: 11:00 PM). The orders board shows
  "C102 freight ready 11:00P"; it can't be loaded before then. (Claude suggestion, Wayne
  approved 2026-12-04)
- [decided] Grading: if the player called the store and dispatched it last, a missed window
  does NOT count against the player; it goes on the store manager's record (store trust
  history: "their own fault"). If the player never noticed and never called, it counts against
  the player. (Claude suggestion + Wayne, 2026-12-03)
- [decided] Stores with a pattern of problems: the player can call them before the orders are
  pulled, during the pre-order period (shift_flow.md). (Wayne, 2026-12-03)
- [maybe] (Claude) The call takes a few game minutes; some managers don't answer right away.
- [decided] If the order never comes, the player (the manager) decides what to send: last
  week's order as an estimate, or the store's default minimum order (essentials only, so the
  store still gets the basics). Risk: wrong pallets, complaints. (Wayne, 2026-12-03)
- [decided] Each store has a default minimum order by zone (data/stores.csv: min_dry,
  min_cool, min_frz).
- [maybe] (Claude) Store manager trait: "misses the cradle" (shows on the store board history).
- [maybe] (Claude) Real 1980s grocers used handheld order terminals that sat in a cradle and were
  polled over the phone line. In the game, use a generic name ("order unit"), no brand names.

## Sectors (Wayne, 2026-12-03)
- [decided] Stores are grouped into sectors so players can tell which stores are near each other
  without looking at the map all the time; helps when planning several stops on one run.
- [decided] Start easy: 4 sectors around the warehouse, using the clock face:
  A = 12-3 o'clock, B = 3-6, C = 6-9, D = 9-12. (Letters chosen by Claude; Wayne said alpha or
  number.)
- [decided] Store IDs start with their sector: A103, B101, C102, D104, etc. (data/stores.csv has
  a sector column; travel_times.csv uses the new IDs.)
- Level 1: A = A103 Harbor Plaza, A107 Lakeview, A109 Valley Jct; B = B101 Elm Street,
  B105 Riverside; C = C102 Mill Road, C106 Pine Crossing, C110 Summit; D = D104 Oak Hill,
  D108 Cedar Park.
- [decided] Sectors carry on as the company grows: new warehouses and stores get new sectors.

## Growth and new warehouses (Wayne, 2026-12-03)
- [decided] At first, new stores open in one direction (one side of the map).
- [decided] At some point the distribution director/manager realizes it would be cost effective
  to build a new warehouse out there, to cut the time and expense of supplying those stores, and
  to add more stores in that area. (Ties to the upper management job of siting warehouses,
  levels.md.)
- [decided] Sector A is the growth direction (it already has the farthest store, A109 Valley Jct).
  As stores open past it, the long runs pile up until a second warehouse there makes sense.
  (Claude suggestion, Wayne approved 2026-12-03)
- [decided] Growth can also come from store VOLUME, not just distance: a sector can end up with
  so many stores (or so much volume) that another warehouse makes sense to handle it.
  (Wayne, 2026-12-03)
- [idea] Volume growth can include a super store (one very large store with big orders).
  (Wayne, 2026-12-03)
- [decided] Super store details (number of docks, drop trailers, loads per night, grand opening
  handling) and when growth justifies a new warehouse are decisions for the distribution
  director/manager, i.e. the player at the director levels (8-10). (Wayne, 2026-12-03)
- [idea] (Claude suggestion, Wayne said file all 2026-12-03) Things that director could weigh: 3 docks with drop trailers at each; 4-6
  loads a night; grand opening week with heavy orders and a VIP store manager; rising overtime
  and late deliveries in the sector as the signal that a new warehouse is needed.
- [idea] Volume signals for the director (Claude, Wayne said file all 2026-12-03): a super store
  plus a few regular stores in one sector start to argue for a new warehouse; the player sees it
  in rising overtime and late deliveries in that sector before the boss says it. A super store
  eats warehouse doors and drivers on its own.

## Extra freight (Wayne, 2026-12-04)
- [decided] Extra freight sent by OUR mistake (more than the store ordered): the store takes only
  as much as it has room for (dry: its receiving room; cold: its cooler/freezer room). The rest
  is refused and rides back to the warehouse.
- [decided] Extra because the store didn't get its order in on time (e.g. we sent last week's
  order): the store takes it all.

## What the store manager cares about (Wayne, 2026-12-04)
- [decided] The store manager only cares if his stockers don't have stock. As long as the
  freight arrives during the stocking window, he's fine; dock waits and other trucking problems
  don't bother him.
- So store trust and complaints come from freight that misses the stocking window (late, short,
  or missed), not from how the trucks got there.

## Why drop trailers (Wayne, 2026-12-04)
- [decided] The point of drop trailers is to keep drivers moving: at a multi-dock store the driver
  drops the loaded trailer and leaves, instead of waiting for a dock or doing a live unload.
- [idea] (Claude) The trade-off: the driver saves the unload time and any dock wait, but the
  trailer is out of the pool until the store crew empties it and it's brought back (swap on the
  next delivery, or a bobtail run; see research_2026-12-04_trailer_retrieval.md). Best on heavy
  nights when driver hours are tight and there are spare trailers.

## Drops at one-dock stores (Wayne, 2026-12-04)
- [decided] On really busy nights, even a one-dock store can take a dropped trailer: the driver
  leaves the trailer at the store and heads back to the warehouse for another trailer and
  another route.
- [decided] The dropped trailer gets picked up by another truck when it makes a delivery there
  (swap), by a bobtail run, or the next day.
- [maybe] (Claude, to confirm) While a dropped trailer sits at a one-dock store, it holds the
  dock until the store crew empties it; the crew starts at 10 PM. The next truck swaps it out
  once it's empty, or waits like any dock wait.
- [maybe] (Claude, to confirm) A trailer picked up "the next day" is missing from tomorrow
  night's yard (one fewer trailer to plan with).
- [decided] Only a FULL trailer going to one store gets dropped. A multi-stop run's last stop is
  a small unload, and the route already has the earlier unloads in its time. (Wayne, 2026-12-04)
- [decided] Fleet grows by 2 dry vans (TR13, TR14) to make drops workable: 14 trailers at
  level 1. (Wayne, 2026-12-04)
- [idea] (Claude, from test_08) At a one-dock store the dropped trailer holds the dock until the
  crew empties it after 10 PM, so drops work best at stores that get only one dry load before the
  cold arrives after midnight; at stores with a second dry load, the drop pushes that delivery
  later.
- [decided] Plan drops accordingly: don't leave a trailer at a store where it would block the
  next delivery, because the stockers couldn't unload it before the next truck arrives.
  (Wayne, 2026-12-04) The planning screen warns "Drop blocks next delivery" when it would
  (simulator: test_08b_drop_blocks_dock.txt shows the warning).
