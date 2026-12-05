# Screen 7: Store board

Claude's best guess (2026-12-05), to discuss. All stores at once, plus one store's view.
Shows the trucks scheduled to arrive (Wayne 12/3), receiving room, cooler/freezer room,
dock status including dropped trailers, and whether the stockers have stock (the only thing
the store manager cares about; 12/4).

## 7a: All stores

```
+----------------------------------------------------------------------+
| STORE BOARD                  Monday, Night 1     11:20 PM   Week 1   |
+----------------------------------------------------------------------+
| Store  Name           Dock          Next truck       Got  Stock      |
|----------------------------------------------------------------------|
| A103   Harbor Plaza   free          Earl   11:31P    34%  OK         |
| A107   Lakeview       unloading     Vernon 12:05A    49%  OK         |
| A109   Valley Jct     free          Ray    12:45A    37%  OK         |
| B101   Elm Street     unloading     Dottie 12:00A    65%  OK         |
| B105   Riverside      DROP + wait!  Walt   now       36%  OK         |
| C102   Mill Road      free          Vernon  1:30A     0%  late order |
| C106   Pine Crossing  DROP (empty)  Gus     2:10A    69%  OK         |
| C110   Summit         free          Gus    12:30A     0%  opens 10P  |
| D104   Oak Hill       closed        Hank    6:00A     0%  days only  |
| D108   Cedar Park     free          Hank    1:45A     0%  OK         |
|----------------------------------------------------------------------|
| Got = share of tonight's order delivered.  Stock: OK = the stockers  |
| have freight to work; SHORT = they're waiting on us.                 |
+----------------------------------------------------------------------+
```

## 7b: One store (tap a row)

```
+----------------------------------------------------------------------+
| B105 RIVERSIDE   sector SE (E to S)   40 min from GW                 |
+----------------------------------------------------------------------+
| Window 8P-6A   Night crew 10P-7A   Unload (full) 50 min              |
| Receiving room 30   Cooler room 2   Freezer room 1                   |
| Manager: Linda P.   Trust: good   "Just keep my crew busy."          |
|----------------------------------------------------------------------|
| DOCK: TR05 dropped 8:00P by Walt, crew unloading, empty ~10:50P      |
|       Walt (T05/TR14) waiting since 11:20P  -> dock about 11:45P     |
|----------------------------------------------------------------------|
| TONIGHT'S ORDER        DRY  COOL  FRZ                                |
|   Ordered               43    16    8                                |
|   Delivered             24     0    0                                |
|   Still coming          19    16    8                                |
|----------------------------------------------------------------------|
| TRUCKS DUE                                                           |
|   11:45P  Walt   T05/TR14  D19        live unload                    |
|   12:15A  Dottie T01/TR09  F8         FROZEN reefer                  |
|    3:40A  Earl   T02/TR08  C16        COOL reefer                    |
+----------------------------------------------------------------------+
```

Notes
- Store manager names are placeholders (last initial only).
- The "!" rows point at what needs a look (here: a truck waiting behind a dropped trailer,
  the case the planner warns about before the night).
- Pickups (returns, empties) join this board at a later level.
