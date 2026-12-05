# Screen 6: Warehouse board

Claude's best guess (2026-12-05), to discuss. The main board during the night: where every
truck is, its ETA, and its delivery schedule (Wayne 12/3: the map never shows trucks; the
warehouse board does). Also the loading doors and the warehouse crew panel (view only at
level 1).

## 6a: Trucks

```
+----------------------------------------------------------------------+
| WAREHOUSE BOARD              Monday, Night 1     11:20 PM   Week 1   |
+----------------------------------------------------------------------+
| [Trucks] [Doors] [Crew]                     Speed: [||] 1x 2x 4x     |
+----------------------------------------------------------------------+
| Truck    Driver       Status            Where      ETA     Next      |
|----------------------------------------------------------------------|
| T01/TR02 D16 Dottie   unloading         B101       done 11:48P  GW   |
| T02/TR13 D11 Earl     on road  ->       A103       11:31P  unload    |
| T03/--   D13 Vernon   bobtail back      ->GW       11:35P  R2 12:05  |
| T04/TR04 D12 Ray      unloading         A107       done 11:40P  GW   |
| T05/TR14 D17 Walt     at dock  wait     B105 !     dock 11:45P       |
| T06/TR10 D15 Gus      loading           PW door 2  ready 11:30P      |
| T07      D18 Hank     off (starts 1:00A)                             |
|----------------------------------------------------------------------|
| ! = needs a look:  Walt waiting at B105's dock (Dottie's drop).      |
|----------------------------------------------------------------------|
| Tonight: 9 of 24 loads delivered   On time 9/9   Late 0              |
| Overtime so far 0:00   Pops' plan 69:58 paid hrs                     |
+----------------------------------------------------------------------+
```

## 6b: Doors

```
+----------------------------------------------------------------------+
| LOADING DOORS                Monday, Night 1     11:20 PM            |
+----------------------------------------------------------------------+
| Door   Now                       Done      Next up                   |
|----------------------------------------------------------------------|
| GW 1   loading TR05 (Walt R3)    11:35P    TR02 Dottie R3 12:10A     |
| GW 2   empty                     -         TR13 Earl R3 12:40A       |
| GW 3   empty                     -                                   |
| GW 4   loaded TR06 waiting       ready     Gus R3 (late!)            |
| PW 1   loading TR09 FROZEN       11:30P    Dottie R3                 |
| PW 2   loading TR10 multi        11:30P    Gus R3                    |
| PW 3   empty                     -                                   |
|----------------------------------------------------------------------|
| Load 30 min a door. Preloads follow your Leave-at times.             |
+----------------------------------------------------------------------+
```

## 6c: Crew panel (view only at level 1; acting on it around level 5)

```
+----------------------------------------------------------------------+
| WAREHOUSE CREW               Monday, Night 1     11:20 PM            |
+----------------------------------------------------------------------+
|                      Grocery (GW)          Perishables (PW)          |
|----------------------------------------------------------------------|
| Manager on duty      Carl M. (good)        Ruth A. (good)            |
| Shift change         12:00A -> Lou T.      12:00A -> Ed S. (weak)    |
| Crew tonight         14 of 15 (1 out)      9 of 9                    |
| Load time            30 min                30 min (+5 after 12A)     |
| Mistake rate         low                   low (medium after 12A)    |
| Doors open           4 of 4                3 of 3                    |
|----------------------------------------------------------------------|
| Pops: "Ed's half, remind him: last stop loads first."                |
+----------------------------------------------------------------------+
```

Notes
- Status words: loading, at dock wait, on road ->, unloading, dropped, bobtail back, back,
  off. Tap a truck for its run, times so far, and the store it's going to.
- The crew names are placeholders (last initial only, per the naming rule).
- The weak manager's half (after midnight here) is where load-order reminders matter
  (stores_and_warehouses.md).
