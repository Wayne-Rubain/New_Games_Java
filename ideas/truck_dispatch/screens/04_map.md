# Screen 4: Map

A static layout map (boards.md): the warehouses, fleet center, and stores, with the sector lines
and drive times. Never shows trucks; truck locations are only on the boards. Drawn from the
map_x / map_y columns in data/stores.csv and data/warehouses.csv.

## 4a: The whole area

```
+----------------------------------------------------------------------+
|  MAP                    Monday, Night 1          6:12 PM    Week 1   |
+----------------------------------------------------------------------+
| SECTOR D (NW)                    : N      growth -->   SECTOR A (NE) |
|                                  :                          *A109 75m|
|                                  :             *A107 40m             |
|                                  :                                   |
|                                  :                                   |
|                               *D104 20m                              |
|                *D108 40m         :                                   |
|                           [FC]   :   [PW]*A103 20m                   |
| W                                :                                 E |
|..............................[GW]+...................................|
|                                  :     *B101 15m                     |
|                                  :                                   |
|                             *C102 15m             *B105 40m          |
|                                  :                                   |
|                   *C106 40m      :                                   |
|                                  :                                   |
|                                  :                                   |
|                                  :                                   |
| SECTOR C (SW)                    :                                   |
|      *C110 80m                   : S                   SECTOR B (SE) |
+----------------------------------------------------------------------+
| GW grocery warehouse  PW perishables  FC fleet center  * store       |
| 15m = drive time from GW.  Tap a store for its times to the others.  |
+----------------------------------------------------------------------+
| [<< Back]     [Sector A] [Sector B] [Sector C] [Sector D]            |
+----------------------------------------------------------------------+
```

## 4b: One sector (tap "Sector A")

Shows the drive times between the stores in that sector, the ones you'd pair on a run.

```
+----------------------------------------------------------------------+
|  MAP: SECTOR A  (northeast, N to E)              6:13 PM    Week 1   |
+----------------------------------------------------------------------+
|                                                                      |
|                                         *A109 Valley Jct             |
|                                        /                             |
|                                    40m/                              |
|                                      /                               |
|                     *A107 Lakeview--'                                |
|                    /                                                 |
|                20m/                                                  |
|                  /                                                   |
|     [PW]   *A103 Harbor Plaza                                        |
|       \    /                                                         |
|    [GW]--'  20m from GW          B101 Elm Street is 15m from A103    |
|                                  (next door in sector B)             |
+----------------------------------------------------------------------+
| From GW: A103 20m  A107 40m  A109 75m                                |
| Between: A103-A107 20m  A107-A109 40m  A103-A109 55m                 |
| This sector grows: new stores will open past A109.                   |
+----------------------------------------------------------------------+
| [<< Whole map]                                                       |
+----------------------------------------------------------------------+
```

Notes
- Compass sectors around the grocery warehouse: A = northeast (N to E), B = southeast (E to S),
  C = southwest (S to W), D = northwest (W to N). Same four quadrants as the old clock-face
  labels (A 12-3, B 3-6, C 6-9, D 9-12); the map now shows N/E/S/W. (Wayne, 2026-12-04)
- Drive times are averages from data/travel_times.csv; real times vary (rush hour, weather).
- The sector view also points out a close store just over the line (B101 is 15m from A103),
  so players don't treat sectors as walls.
- Sector A is the growth direction; new stores, and later a new warehouse, appear out there.
