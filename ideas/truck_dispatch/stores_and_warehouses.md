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
