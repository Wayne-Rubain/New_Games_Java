# Truck Dispatch (working title): idea notes

One game: warehouses, trucks, stores, service vehicles. NOT a design yet; these are Wayne's
ideas, collected as he thinks of them. Design comes later, when Wayne asks for it.

## Tags

Put one tag at the start of each idea:
- `[idea]` new, not settled
- `[maybe]` interesting, unsure
- `[decided]` Wayne has settled it
- `[dropped]` decided against (keep it, with the reason)

"(Claude)" marks a suggestion from Claude that Wayne has not confirmed.

## Files

| File | What goes there |
|---|---|
| 00_inbox.md | Quick thoughts; sort into the other files later |
| boards.md | The display boards (planning, in-route, truck detail, service, store status) |
| stores_and_warehouses.md | Stores, docks, warehouses, loads, orders |
| trucks_and_drivers.md | Truck types, capacity, drivers |
| service_vehicles.md | Tow trucks, tire service, repairs |
| events_and_problems.md | Breakdowns, rush orders, weather, delays |
| procedures.md | Procedures the player can set as they move up |
| shift_flow.md | How a shift plays: plan phase, run phase, replay |
| goals_and_scoring.md | How you win, how you're scored |
| strategy.md | What a good player learns to do |
| levels.md | Career ladder and progression |
| levels/level_NN.md | One file per level: details that belong only to that level |
| jobs_by_level.md | Every player job, sorted to the level where it becomes required |
| screens/ | Text sketches of the player screens (visual mockups later) |
| research_2026-12-03.md | Claude's deep dive: similar games + what we may be missing (suggestions, not approved) |
| research_2026-12-03_loads_and_hours.md | Mixed loads (multi-temp reefers) and real delivery hours |
| research_2026-12-04_driver_hours.md | How Safeway and Giant (DC, Teamsters Local 639) handled driver hours, pay, unloading in the 1980s |
| research_2026-12-04_scoring_bars.md | Proposed starting bars (free / minor / major) for the shown scoring items, from 120 simulated nights + grocery grace periods |
| research_2026-12-04_trailer_retrieval.md | Getting dropped trailers back from stores: swap vs bobtail, trailer pools |
| rules_for_players.md | Things the game's rules/directions must explain to players |
| estimate_2026-12-03.md | Claude's time/cost estimate to a marketable v1 |
| review_2026-12-04_first_screens_and_gameplay.md | Claude's deep dive on the first screens and gameplay: gaps and suggestions (not approved) |
| review_2026-12-06_fun_and_challenge.md | Claude's fun-and-challenge review (training week and Pops' draft built from it) |
| review_2026-12-12_where_its_going.md | Claude's deep dive: where the game is going, the "too much like work" risk, 8 fun suggestions (not approved) |
| tech_platform.md | Engine and language: Godot 4 + C# (decided 12/3), with the reasoning |
| data/*.csv | Number tables (trucks = tractors + trailers, stores, warehouses, travel_times, drivers); open in Excel, save as CSV |

## Character names (Wayne, 2026-12-03)
- [decided] All characters use normal American first names with a last INITIAL only (e.g.
  "Marge K."). Safer, and avoids stereotype issues. Applies to trainers, drivers, store and
  warehouse managers, and everyone else.
- [decided] Nicknames are positive only (e.g. Pops), for the good or expert workers. None
  for bad or slow workers. (Wayne, 2026-12-03)
- [decided] For now only Pops has a nickname. Driver nickname list saved for later in
  trucks_and_drivers.md.

## Background

- Concept: you run dispatch for a grocery warehouse operation. Stores send orders; you decide
  which truck goes where, in what order, how full.
- Setting: Wayne's Safeway warehouse/logistics years, 1980s: paper manifests, CB radio, no GPS.
- [decided] Live info is on dispatch-office display boards. A static layout map shows the fleet
  center, warehouse(s) and stores, but never truck locations (2026-12-03; replaced "no map" from 12-02).
- [decided] One game, not separate truck and warehouse games (2026-12-02).
- Competition found: Route!, Parcel Delivery Simulator, Cargo Flow 3D. The 1980s grocery
  dispatch angle is open.
- (Claude) Same puzzle core as the batch scheduler idea (limited resources, deadlines, live
  problems); one engine could run both.
