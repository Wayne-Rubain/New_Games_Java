# Screen 2: Tonight's orders

Each store's order by zone in pallets, with its window and how much it can take in.
Sorted by distance group so the near stores are on top.

```
+----------------------------------------------------------------------+
|  TONIGHT'S ORDERS       Monday, Night 1          6:05 PM    Week 1   |
+----------------------------------------------------------------------+
| Store            Dist  Window     DRY COOL FRZ  TOTAL  Recv  Notes   |
|----------------------------------------------------------------------|
| 101 Elm Street   15m   8P-6A       28    10   5    43    30  crew 10P|
| 102 Mill Road    15m   8P-6A      -- NO ORDER YET --     [CALL]     |
| 103 Harbor Plaza 20m   8P-6A       26    12   6    44    32         |
| 104 Oak Hill     20m   6A-2P  *    14     5   3    22    24  DAYS   |
|----------------------------------------------------------------------|
| 105 Riverside    40m   8P-6A       27    10   5    42    30         |
| 106 Pine Crossing40m   8P-6A       15     5   2    22    28         |
| 107 Lakeview     40m   8P-6A       22    16   6    44    34  PRODUCE|
| 108 Cedar Park   40m   8P-6A       15     5   2    22    26         |
|----------------------------------------------------------------------|
| 109 Valley Jct   75m   8P-6A       16     4   2    22    30  LONG   |
| 110 Summit       80m   10P-6A *    15     5   2    22    26  10P+   |
|----------------------------------------------------------------------|
| TOTAL (9 of 10 stores in)        178    72  33   283 pallets        |
|                                   about 14 trailer loads             |
+----------------------------------------------------------------------+
| [<< Desk]                  [Fleet board >>]             [Map]        |
+----------------------------------------------------------------------+
```

Notes
- 102 shows NO ORDER YET (the player called 106 at the pre-order desk but not 102): its order unit wasn't in the cradle (or not seated) when the warehouse
  pulled orders. [CALL] phones the store; the order comes in late. If it never comes, the player picks
  [Last week's order] or [Store minimum]. (Wayne, 2026-12-03)
- * = special-hours store.
- Recv = receiving capacity in pallets (board capacity). Over it is OK when the night crew is
  working, but the unload is slower (rules_for_players.md).
- Tap a store row for its full store board (screen 7): cooler/freezer room, dock status,
  trucks scheduled to arrive.
- Dist is drive time from the grocery warehouse.
