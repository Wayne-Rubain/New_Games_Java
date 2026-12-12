# Deep dive: where the truck game is going (Claude, 2026-12-12)

Wayne asked: where is the truck routing game going, and what would make it more fun and playable?
Everything below is a suggestion until Wayne decides. Nothing here changes a [decided] rule.

## Where it stands (12/7, HEAD 36250ac, 122 tests)
A deep, working planning sim: plan a night (about 25 runs, 7 drivers, 2 warehouses), watch it run on
the boards, read the after-shift report, play a week, new weeks, training week, Normal/Expert,
call-ins with Otis, road-delay and worried-store decisions. The engine is solid and fast.

## The honest risk: the same trap Laser Fleet hit
On 12/10 Wayne dropped the chess-like Laser Fleet: "way too boring," brainy niche, won't sell. The
truck game is closer to that than to the battle game Wayne now plays for fun:
- Most of the player's time goes to **filling in forms** (Add run: stores, pallets, trailer,
  tractor, time), about 25 a night. That is work, not play.
- The fun moments (a call comes in, a truck is late, the grade lands) are **few and quiet**: 1-3
  events a night, no sound, a text report.
- One night takes a long time to plan, and a week is six of them. Hard to play on a phone.

The good news: the engine, the boards, Pops and the 1980s setting are exactly what the hits in this
space are built on. The fix is mostly **what the player does each minute**, not a rebuild.

## What the dispatch hits have in common
| Game | What it is | Result (estimates unless marked announced) |
|---|---|---|
| 911 Operator | Send limited units to live calls on a city map | about 332,000 copies on Steam, 89% positive |
| Dispatch (2025) | Superhero dispatcher, characters and comedy | 1 million in 10 days, 3 million by New Year (announced) |
| Flight Control | Draw paths for planes, quick rounds, phone | about 3.8 million copies |
| Mini Motorways | Draw roads as the city grows | 9 million players (announced) |

What they share: **live decisions every few seconds or minutes, things you can see moving,
characters with personality, short rounds, and a clear score.** None of them asks the player to
type a plan.

## Suggestions, biggest payoff first

### 1. Plan by tapping, not by forms (the fun review's #3, still open)
- Tap a store on the Unassigned list, tap a driver: Pops fills in trailer, tractor and time. Edit
  is there if you want it.
- **"Pops, finish it"** button: he fills whatever you haven't planned, so you only work the part you
  care about.
- Drag a run on the Timeline to move it earlier, later, or to another driver.
- Goal: a night planned in about 5 minutes, not 30. This is also what makes a phone version possible.

### 2. Make the night run the main event
Right now the night is mostly watching. Make it the part players talk about:
- **More, smaller calls:** 4-8 a night instead of 1-3, each a quick choice (10-20 seconds). Driver
  wants to stop for coffee, store asks to take an extra pallet, a dock door jams, a reefer runs warm.
- **Service trucks** (already designed, from Wayne's TRRPT trouble-ticket program): a breakdown opens
  a ticket and you send the tow truck or tire truck. Limited service trucks = a real juggling act.
- **The pegboard:** keep "no truck locations on the map" (decided 12/3), but show a 1980s dispatch
  pegboard: each driver a route strip with a magnet that slides from stop to stop as they radio in.
  Authentic for the period and you can *see* the night moving.

### 3. Sound and feel (Wayne's Laser Fleet lesson: "sound and the visuals really add to the game")
- CB radio static and chatter on calls, the office phone ringing, air brakes and a diesel at the
  dock, a rubber stamp thump on OK / LATE, a typewriter on the report.
- The grade lands with a little moment (stamp slams down, Pops reacts).
- Same Sound Test screen approach as Laser Fleet so Wayne picks by ear. Cheap, big effect.

### 4. Drivers as characters (what made Dispatch sell)
- Each driver gets a quirk and a few radio lines: the fast one who speeds, the chatty one who is
  always late from the coffee stop, the steady one you give the hard routes.
- Small stories across a week: a rookie who gets better if you give them easy routes, a veteran
  near retirement. Pops' retirement at the end of the training week as a real send-off.
- Wayne's own Safeway memories are the gold here (same as the Hearts co-worker idea).

### 5. A simple score on top: 1-3 stars a night
Keep the detailed buckets in the report, but lead with stars (or a paycheck stamp). Stars are easy
to read, easy to chase, and fit a phone. "3 stars on every night of week 1" is a goal anyone gets.

### 6. A twist every night (the fun review's #4, still open)
One card per night: a store promo, a road closure, a trailer in the shop, a heavy Friday, a snow
night, a store grand opening. Keeps Tuesday to Saturday from being "press Next night".

### 7. Something to look forward to: build the career ladder
The 10-level ladder is designed but not built, so there is nothing to earn yet.
- A **promotion** after a good week: new title, a bigger district, new stores, a new truck type.
- Unlocks along the way (a second service truck, a double-dock store, holiday weeks).
- Level 2 is the natural next build.

### 8. Short modes for phone and replay
- **Rush Night:** one small night (3-4 drivers, 8-10 runs), 5 minutes, beat the clock.
- **Daily challenge:** same night for everyone that day, stars to compare.
- These double as the free demo and the phone version.

## Not recommended now
- More realism systems (fuel, picking, maintenance schedules) unless they show up as a quick event.
- More score categories.
- Online play (shelved).

## Cheap test first (what worked for Laser Fleet)
Build one **fast night**: tap to plan, "Pops, finish it", 5-6 calls during the night, a few sounds,
stars at the end. Test: after one night, does Wayne want to play the next one right away? If yes,
roll the same changes into the full week.

## Questions for Wayne
1. Does the "too much like work" risk match how the game feels to you when you play it?
2. Pegboard with moving magnets: OK with the no-truck-map rule, or not the 1980s office you remember?
3. Stars on top of the grade: yes or no?
4. Which drivers from your Safeway years could become characters?

## Sources
- 911 Operator: https://raijin.gg/app/503560/911_Operator
- Dispatch: https://gamingbolt.com/dispatch-adhoc-studio-confirms-over-1-million-copies-sold-in-10-days ,
  https://wccftech.com/adhoc-studio-dispatch-over-3-million-copies-sold/
- Flight Control: https://en.wikipedia.org/wiki/Flight_Control
- Mini Motorways: https://nzgda.com/news/mini-motorways-celebrates-nine-million-players-as-dinosaur-polo-club-launches-new-creative-mode
- Earlier reviews: review_2026-12-04_first_screens_and_gameplay.md, review_2026-12-06_fun_and_challenge.md
