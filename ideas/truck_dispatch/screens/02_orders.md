# Screen 2: Tonight's orders

Each store's order by zone in pallets, with its window and how much it can take in.
Grouped by sector (compass quadrants around the grocery warehouse), so stores near each other are
listed together; handy when planning several stops on one run.

```
+----------------------------------------------------------------------+
| TONIGHT'S ORDERS       Monday, Night 1          6:05 PM    Week 1    |
+----------------------------------------------------------------------+
| Store             Dist Window   DRY COOL FRZ TOTAL Recv Notes        |
|----------------------------------------------------------------------|
| SECTOR A  NE (N to E)                                                |
| A103 Harbor Plaza  20m 8P-6A     26   12   6    44   32              |
| A107 Lakeview      40m 8P-6A     22   16   6    44   34 PRODUCE      |
| A109 Valley Jct    75m 8P-6A     16    4   2    22   30 LONG         |
|----------------------------------------------------------------------|
| SECTOR B  SE (E to S)                                                |
| B101 Elm Street    15m 8P-6A     28   10   5    43   30 crew 10P     |
| B105 Riverside     40m 8P-6A     27   10   5    42   30              |
|----------------------------------------------------------------------|
| SECTOR C  SW (S to W)                                                |
| C102 Mill Road     15m 8P-6A    -- NO ORDER YET --      [CALL]       |
| C106 Pine Crossing 40m 8P-6A     15    5   2    22   28              |
| C110 Summit        80m 10P-6A*   15    5   2    22   26 10P+         |
|----------------------------------------------------------------------|
| SECTOR D  NW (W to N)                                                |
| D104 Oak Hill      20m 6A-2P *   14    5   3    22   24 DAYS         |
| D108 Cedar Park    40m 8P-6A     15    5   2    22   26              |
|----------------------------------------------------------------------|
| TOTAL (9 of 10 stores in)          178   72  33   283 pallets        |
|                                    about 14 trailer loads            |
+----------------------------------------------------------------------+
| [<< Desk]                  [Fleet board >>]             [Map]        |
+----------------------------------------------------------------------+
```

Notes
- C102 shows NO ORDER YET (the player called C106 at the pre-order desk but not C102): its order unit wasn't in the cradle (or not seated) when the warehouse
  pulled orders. [CALL] phones the store; the order comes in late. If it never comes, the player picks
  [Last week's order] or [Store minimum]. (Wayne, 2026-12-03)
- * = special-hours store.
- Recv = receiving capacity in pallets (board capacity). Over it is OK when the night crew is
  working, but the unload is slower (rules_for_players.md).
- Tap a store row for its full store board (screen 7): cooler/freezer room, dock status,
  trucks scheduled to arrive.
- Dist is drive time from the grocery warehouse.
