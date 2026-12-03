# Screen 5: Planning (build loads and routes)

The heart of the game. The clock is stopped while you plan. You plan driver by driver: each
driver gets one or more runs; each run = tractor + trailer + stops. The game fills in the
times from the average numbers (actual times will vary once the night runs).

Two views, switched with a tab: **Driver plan** (build runs) and **Night timeline** (see the
whole night at once).

## In plain words (Wayne, 2026-12-03)
Go down the driver roster and give each driver their runs (trips), using the tractors and
trailers that are available, until the whole night is scoped out. Then press Start night.
A run = one trip: load at a warehouse, drive to the store(s), unload, come back.

## View A: Driver plan

```
+----------------------------------------------------------------------+
|  PLANNING  (clock stopped)  Monday, Night 1      6:20 PM    Week 1   |
+----------------------------------------------------------------------+
| [Driver plan]  [Night timeline]           Loads left: 11 of 14       |
+----------------------------------------------------------------------+
| DRIVER  D16 Dottie S.   FAST/FAST   On duty 7:15 PM   Hrs used 4:05  |
|----------------------------------------------------------------------|
| RUN 1  T01 + TR10 multi-temp   Load at PW door 1   7:15-7:45 PM      |
|   Zones:  FRZ 6 | COOL 16 | DRY 0          = 22 of 22 pallets         |
|   Stop 1  107 Lakeview   arr 8:25  unload 55m  done 9:20  window OK  |
|   Back to GW 10:00 PM                                                |
|----------------------------------------------------------------------|
| RUN 2  T01 + TR01 dry van      Preloaded at GW door 2                |
|   Zones:  DRY 24                           = 24 of 24 pallets         |
|   Stop 1  101 Elm Street arr 10:20 unload 45m  done 11:05 window OK  |
|   Back to GW 11:20 PM                                                |
|----------------------------------------------------------------------|
| [+ Add run]   [Edit run]   [Remove run]        [Next driver >>]      |
+----------------------------------------------------------------------+
| UNASSIGNED ORDERS (pallets)        DRY  COOL  FRZ                    |
|   101 Elm Street   (rest)           4    10    5                     |
|   102 Mill Road                    16     4    2   SLOW              |
|   103 Harbor Plaza                 26    12    6                     |
|   ...  (tap to see all)                                              |
+----------------------------------------------------------------------+
| CHECKS                                                               |
|  ! 101 Elm Street: 2nd load still unassigned (19 pallets)            |
|  ! 110 Summit: no truck yet; opens 10 PM                             |
|  ok Dottie: 4:05 of 15:00 on duty, 2:20 of 10:00 driving             |
+----------------------------------------------------------------------+
| Pops' plan: 14 loads, 7 drivers, no OT    [Ask Pops]  [Start night>>]|
+----------------------------------------------------------------------+
```

## View B: Night timeline

One row per driver and per loading door, 6 PM to 8 AM. Shows gaps, overlaps, and door
conflicts at a glance.

```
+----------------------------------------------------------------------+
|  PLANNING  (clock stopped)  Monday, Night 1      6:30 PM    Week 1   |
+----------------------------------------------------------------------+
| [Driver plan]  [Night timeline]                                      |
|          6P   8P   10P  12A  2A   4A   6A   8A                       |
|          |    |    |    |    |    |    |    |                        |
| D16 Dot     [==107==][=101=][==103==]   .                            |
| D12 Ray       [=====109=====][==105==]                               |
| D11 Earl         [==106==][==102 SLOW==]                             |
| D13 Vern            ...not planned yet...                            |
|----------------------------------------------------------------------|
| GW door 1   ##  ##   ##                                              |
| GW door 2      ##  ##                                                |
| PW door 1   ##     ##  !!  <- two trucks want this door at 11 PM     |
|----------------------------------------------------------------------|
| Store windows:  104 Oak Hill  6A-2P   110 Summit 10P-6A              |
|----------------------------------------------------------------------|
| WHAT'S FREE AT  [<]  10:00 PM  [>]     (drag the marker)            |
|   Drivers: D16 Dottie (11:00 left)   D11 Earl (12:40 left)           |
|   Trailers empty in yard: TR10 (GW), TR02 (GW)                       |
|   Doors open: GW 2, GW 4, PW 3                                       |
+----------------------------------------------------------------------+
| [<< Driver plan]                  [Ask Pops]      [Start night >>]   |
+----------------------------------------------------------------------+
```

## How building a run works (draft)
1. Pick a driver (from the fleet board or "Next driver").
2. Add a run: pick a tractor and a trailer (dry, reefer, multi-temp).
3. Multi-temp: set the bulkheads (pallets of frozen / cooler / dry).
4. Add stops in order; pick how many pallets of each zone go to each stop.
5. The trailer is loaded in reverse stop order automatically at level 1 (the weak warehouse
   manager reminder comes in at level 2).
6. The game fills in load time, travel, unload, return, using the averages, and shows the
   driver's hours used.
7. Checks update live: windows missed, store over receiving capacity, driver over hours,
   door conflicts, loads still unassigned, wrong trailer for the zone (frozen on a dry van).
8. "Start night" is allowed even if the plan isn't finished (stores with no truck). The
   trainer warns first (Pops: "You've got stores with no truck, kid. You sure?"). Later runs
   can be planned while the night is running. (Wayne, 2026-12-03)

## Notes
- Trainer line at the bottom: the trainer's plan summary as par (level 1 only). "Ask" is free
  on novice at level 1.
- A store needing 2 loads shows "(rest)" after the first is assigned.
- Close stores lend themselves to repeat runs by one driver (Dottie's night above).
- On a phone, the three parts (driver plan, unassigned, checks) may be three swipe panels
  instead of one tall screen.
