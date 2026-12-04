# Display boards

- [dropped] No map. (2026-12-02; replaced by the layout map below, Wayne 2026-12-03)
- [decided] Live info is on dispatch-office display boards. Different boards for different info.

## Layout map (Wayne, 2026-12-03)
- [decided] The map shows the sector lines (clock-face quadrants A-D around the warehouse).
- [decided] There is a map, so the player can see where the fleet center and the warehouse(s)
  are in relation to the stores, and how the stores sit relative to one another.
- [decided] The map does NOT show truck locations. It is a static layout only.
- [decided] Truck locations come only from the boards: the warehouse board shows where each
  truck is, and the store boards show which trucks are due.
- [decided] The map shows the drive time on each road between points (from
  data/travel_times.csv). (Wayne, 2026-12-03)

## Planning board (start of shift)
- [idea] Shows the trucks, warehouse loads, and store stops.

## Warehouse crew panel (on the warehouse board) (Claude suggestion, Wayne approved 2026-12-03)

| Shown | Why it matters |
|---|---|
| Manager on duty | Whose half of the night it is |
| Crew size tonight | A short crew (call-ins) loads slower |
| Load time per trailer | Average time to fill a trailer |
| Mistake rate | Wrong or missing pallets show up as store complaints |
| Loading doors open | One truck per door |

- [decided] Level 1: the player only sees the crew and plans around it (e.g., send big loads in
  the good manager's half).
- [decided] Around level 5: the player can act on the crew (approve warehouse overtime, extra
  hands for holiday weeks, answer the weak manager's In box requests).

## Yard list (Wayne approved 2026-12-03; screens/11_yard_list.md)
- [decided] Every trailer: type, where it is (GW yard, PW yard, at a door, on the road, at a
  store), loaded or empty, and when it's due back. Based on the 1980s "yard check".

## "What's free at...?" time slider (Wayne approved 2026-12-03)
- [decided] On the night timeline, drag a marker to any time; every board shows what will be
  free then: drivers back with hours left, empty parked trailers, open doors.

## Where the player gets resource info (Claude, Wayne approved 2026-12-03)

| Resource | 1980s source | In the game | Updates |
|---|---|---|---|
| Store needs | Order unit in the store cradle, pulled at a set time | Orders board | Start of night; late orders, rush orders, changes during the night |
| Drivers | Sign-in sheet, start times, call-ins | Fleet board: start time, hours left, status | Call-ins before shift; status as runs happen |
| Tractors | Shop report | Fleet board: ready / shop / spare | Breakdowns |
| Trailers | Yard check | Yard list | Every trailer move |
| Loading doors | Door schedule on the warehouse wall | Warehouse board | As loads finish or run late |
| Warehouse crew | Shift report | Crew panel | Midnight shift change, call-ins |

## In-route board
- [idea] Each truck on the road: distance, ETA, next planned stop, etc.

## Warehouse board (Wayne, 2026-12-03)
- [decided] Shows every truck's current location, its estimate (ETA), and its delivery schedule.
  This is where the player tracks trucks, since the map doesn't show them.
- [maybe] (Claude) The in-route board above may just be this board.

## Truck detail
- [decided] Truck boards show the driver's name and driver number. (Wayne, 2026-12-03)
- [idea] Pull up one truck. Shows its info, including service issues.

## Service board(s)
- [idea] The limited service vehicles (tow trucks, tire service, etc.) and where they are.
- [idea] Breakdown calls show up here as trouble tickets (see service_vehicles.md). (Wayne, 2026-12-03)

## Store status board
- [idea] All stores at once, plus an individual store view.
- [decided] Each store's board lists the trucks scheduled to arrive there. (Wayne, 2026-12-03)
- [decided] Store board shows the store's receiving capacity; with the night crew working it can
  be exceeded at the cost of a longer unload. (Wayne, 2026-12-03)
- [decided] Store info screen shows cooler and freezer room (pallets) for early perishables.
  (Wayne, 2026-12-03)
- [idea] Individual store view: dock status (free / unloading / trucks waiting), next truck due
  and ETA, delivery window, what the store is short on.
- [idea] Store board also shows pickup volume waiting at each store and how much room the
  store has before it's full (see stores_and_warehouses.md). (Wayne, 2026-12-03)

## In box board (Claude, Wayne approved 2026-12-03)
- [decided] Requests from the lower levels arrive here as paper memos (see jobs_by_level.md).
- [decided] Ignored memos come back later as problems.

## Look
- [maybe] (Claude, Wayne said save for later 2026-12-03) Optional "teletype mode": show every
  board as plain text, like the screens/ sketches and the old teletype games. Nostalgia for
  old-timers, and handy for testing.
- [maybe] (Claude) 1980s dispatch office look: split-flap, chalkboard, or green-screen boards.

## Resource timelines while planning (Claude suggestion, Wayne said save for now 2026-12-04;
## trailer-return checks approved 2026-12-04, see below)
- [idea] Gaps in the current sketches: tractors have no timeline (could double-book T01);
  trailers only have the yard list snapshot; store docks have no timeline.
- [idea] Timeline tabs on planning: Drivers | Tractors | Trailers | Doors | Store docks, same
  6 PM-8 AM bar view for each.
- [idea] Smart pickers: when adding a run, the tractor/trailer list shows when each is free
  (e.g. "TR10 free 6:30-7:15P, then 10:00P on"; "TR01 busy until 11:20P (Dottie, B101)").
- [idea] Checks catch double-booked tractors/trailers and two trucks due at one dock together.

## Planning screen decisions from the test runs (Claude suggestions, Wayne approved 2026-12-04)
- [decided] Each run has a "Leave at" time (default: as soon as it's loaded). Or the player sets
  "Arrive by" at the first stop and the game works back to the leave time. Stop times update live.
- [decided] The warehouse times the loading to finish just before the truck leaves, so doors and
  trailers stay free until they're needed.
- [decided] The game fills in which warehouse a load comes from (cold at PW, dry at GW), the
  reefer setting (frozen only = FROZEN, otherwise COOL; the player can change it and gets a
  warning if the freight doesn't match), and the multi-temp bulkheads.
- [decided] Trailer returns: smart pickers show when each trailer is due back; the plan check
  warns "TR12 due back ~1:28A, this run needs it by 12:55A"; the yard list gets a "next run"
  column; warn when there's less than 30 minutes of slack between a trailer's return and its next
  use, since real times run long.
