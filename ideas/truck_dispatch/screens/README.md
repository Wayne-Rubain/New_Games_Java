# Player screens (text sketches)

Text sketches of what the player sees, level 1 first. Visual mockups come later, once the
layouts settle (Wayne, 2026-12-03). Numbers come from ../data/*.csv. Everything here is a
draft to change.

| # | Screen | File | Status |
|---|---|---|---|
| 1 | Pre-order desk (tasks, time left, trainer's memo) | 01_pre_order_desk.md | draft |
| 2 | Tonight's orders | 02_orders.md | draft |
| 3 | Fleet board (tractors, trailers, drivers) | 03_fleet_board.md | draft |
| 4 | Map (whole area + one sector) | 04_map.md | built 12/6 as the planning screen's Map tab (MapView.cs) |
| 5 | Planning: driver plan, trailer picker, timeline tabs, week schedule | 05_planning.md | redone 12/5 (Claude guess, to discuss) |
| 6 | Warehouse board: trucks, doors, crew panel | 06_warehouse_board.md | built 12/6 as the night screen's Warehouse tab (doors now/next, loads out, yard; crew panel view-only text). Trucks = the Trucks tab. To review |
| 7 | Store board: all stores + one store | 07_store_board.md | built 12/6 as the night screen's Stores tab (dock, next truck, got %, stock; click = one store's trucks and freight). Store manager names left out. To review |
| 8 | Run phase (1x / 2x / 4x) | built in Godot (NightScreen.cs), first pass 12/5; no text sketch | watch + events + decisions 1-2 (12/5) |
| 9 | After-shift report: grade, time lost, Pops, replay, week so far | 09_after_shift.md | built 12/6: report card + where time was lost (top 3) + good call; Replay (timeline + slider + jump to waits); Week so far. To review |
| 10 | In box | 10_in_box.md | to do |
| 11 | Yard list (every trailer, where it is) | 11_yard_list.md | draft |

Sketch width is kept to about 72 characters so it also works on a phone held sideways.

- [decided] The text sketches are OK for now as layouts. They will need real polish (visual
  design) before this is a game people enjoy playing. (Wayne, 2026-12-03)
- Wayne: the sketches remind him of the teletype Star Trek games he used to play.
