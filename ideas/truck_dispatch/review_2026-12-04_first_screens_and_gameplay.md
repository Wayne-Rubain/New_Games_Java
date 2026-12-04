# Review: first screens and gameplay (Claude, 2026-12-04)

Wayne asked for a deep dive on the route game: how to improve it, and what's missing on the
first screens and in the gameplay. Everything here is a Claude suggestion until Wayne decides.
Reviewed: screens 01-05 and 11, the Night 1 packet, data/*.csv, and all topic files.

**STATUS (Wayne, 2026-12-04): saved for discussion.** Nothing here is decided. We'll go through
these items later and pick which ones to implement. The Night 1 paper test is only a flow check
with a simple load night; the rules and goals aren't all set yet, so it isn't meant to be
balanced or complete.

## The short version

The planning side is in good shape. The biggest gaps are:
1. Night 1 is probably too easy on drivers (the math below): there's no squeeze.
2. Nothing at level 1 costs money or hours, so there's nothing to save. "Use fewer
   drivers" isn't rewarded.
3. The run phase (screen 08) isn't designed: what the player DOES during the night.
4. The after-shift report (screen 09) isn't designed, and it's where the learning happens.
5. The first night in the real game is too much at once for a new player.

## 1. Is Night 1 hard enough? (the math)

Rough work for tonight's 15 loads (14 + C102), using the average times:
- Driving out and back: about 1,000 minutes = ~17 hours.
- Unloading: ~15 stops x ~50 min = ~12.5 hours.
- Loading / hooking: ~15 x 20 min = ~5 hours.
- Total: about 34-35 driver hours.

Available: 7 drivers x ~12 hours of night (6:30 PM-7 AM) = ~84 hours.
So the night needs well under half the driver time on hand; 4 or 5 drivers could cover it.
Doors are slack too (GW 4 doors x 30 min = room for 90+ loads a night).

The real squeeze tonight is the cold trailers (6 for 10 stores, cold landing midnight-6 AM)
and the one-dock stores. That may be enough, but the paper test will show it.

Suggestions:
- [decided 2026-12-04] **8-hour guarantee, overtime after 8 at time-and-a-half**, with the
  10/15 hour limits kept as hard limits. No seniority, no Saturday premium (trucks_and_drivers.md). 7 drivers x 8 = 56 straight hours for ~35 hours of work, so
  using drivers well finally matters, and OT becomes real. (Fits the 1980s Teamsters day.)
- [maybe] **Driver start times come from the sign-in sheet** (set by seniority/bid), not
  picked by the player: e.g. 2 start at 7 PM, 3 at 9 PM, 2 at 11 PM. More realistic and a
  real constraint. Wayne: how did start times work at Safeway?
- [maybe] Tune volume after the paper test: more pallets per store, or fewer drivers.

## 2. A cost signal at level 1

The level 1 scorecard lists "trucks and runs used" and "overtime", but nothing has a price,
and with slack drivers there's no overtime. Suggestions:
- [maybe] **Cost of the night** in plain numbers: paid driver hours (+OT at 1.5x) + miles.
  Pops' plan is par. Shown on the after-shift report: "Your night: $3,410. Pops: $3,180."
- [maybe] Tonight's goals shown up front on the planning screen (on-time, cost vs par, no
  warm docks), so the player knows what they're aiming for before Start night.

## 3. The run phase (screen 08) needs decisions

If nothing happens during the night, the run phase is just watching. At level 1 every night
should bring a few decisions (3-5), each with real choices:
- C102's order arrives: which driver/trailer, now or later?
- A driver runs late at a dock: hold the next truck or send it on?
- A store calls: "where's my truck?" (answer, or ignore and lose trust).
- Rush order ("we're out of milk at B105"): add a stop, send a truck, or say no.
- A tractor won't start / a flat (the trainer handles the repair at L1, but the player
  re-plans the runs).
- A preloaded trailer was loaded out of stop order (weak manager's half).
Plus pause / 1x / 2x / 4x, and the night timeline as the main run board.

## 4. The after-shift report (screen 09) is the teacher

This is where players learn, so it should be designed early:
- The scorecard vs par, line by line.
- The top 3 places time was lost ("TR10 sat at PW door 1 for 40 minutes").
- One thing done well, named ("Good call: cold to A107 after midnight").
- Pops' comment in his voice.
- The replay timeline (already approved).

## 5. The first night in the real game

The paper test is a full level 1 night, which is right for testing. But a brand-new player
gets 10 stores, 2 warehouses, 3 trailer types, bulkheads, a missing order, and a freshness
rule all at once. Suggestion:
- [maybe] **Ramp up across the first week**: Night 1 Pops has built most of the plan and the
  player finishes 2-3 drivers; Night 2 adds the cold loads; Night 3 the late-order call; by
  Night 6 the player plans everything. Each night teaches one new thing.

## 6. Screens: what to add or change

| Item | Gap | Suggestion |
|---|---|---|
| Tonight's goals | Player doesn't see the target until the report | Goals strip on the planning screen |
| Trailer start positions | Packet says "6 ready" but not where (GW or PW yard) | Yard list at 6:30 PM; reefers start at PW, dry at GW |
| Tractor/trailer/dock timelines | Saved 12/4 (boards.md) | Build with the pickers |
| Ask Pops | Button exists, output undefined | Pops gives one hint, not the whole plan |
| Start from a plan | Building 15 loads from zero is a lot of clicks | "Start from last week's Monday" or "Start from Pops' draft"; the fun is improving it |
| Tight windows | Averages hide risk | Flag arrivals within 30 min of a window edge as TIGHT |
| Early arrival | Not defined | Truck that arrives before the window waits at the store (time lost) |
| Pre-order tasks | Shop report / weather may find nothing | Each night, something worth finding behind most tasks, or players learn to skip them |
| Screens 06 / 07 | Overlap with the yard list and timeline | Maybe fold into fewer screens at level 1: desk, orders, fleet, map, planning (with tabs), run board, report |

## 7. Week-to-week variety

- [maybe] **Day-of-week volume**: grocery volume is heavier before the weekend (Thu/Fri), so
  Monday is lighter and Friday is the crunch. Same stores, different nights.
- [maybe] Things carry over between nights: store trust, order history (C102 late again?),
  trailers left at stores, a driver who called in Monday more likely to call in again.

## 8. Small fixes found

- screens/05: the night timeline still shows Earl taking C102 (no order yet).
- screens/05: "Pops' plan: 14 loads, 7 drivers" should count C102 (15 loads).
- Packet: B101's "crew 10P" note was dropped from the orders table (all stores' crews start
  at 10 PM anyway, so maybe drop it from screen 02 too).
- Fleet board shows "Hrs left 15:00" but not driving hours left (10:00); planning shows both.
- data/travel_times.csv had two broken rows (fixed 12/4).

## 9. Questions for Wayne (from your Safeway years)

1. How did driver start times work: fixed by seniority/bid, or set by dispatch each night?
2. Was there a guaranteed 8 hours pay, with OT after 8?
3. When did produce and dairy actually land at the stores?
4. Roughly how many trailers did a typical store get a night?
5. What happened when a truck got to a store early?

## Suggested order

1. Wayne plays the Night 1 paper test (it will answer #1 on its own).
2. Decide 8-hour OT + sign-in start times + cost of the night.
3. Sketch 09 after-shift report, then 08 run phase with the level 1 events.
4. Plan the first-week ramp-up.
5. The rest of the screen fixes.
