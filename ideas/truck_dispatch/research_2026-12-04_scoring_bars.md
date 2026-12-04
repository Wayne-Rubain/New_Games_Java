# Research: starting values for the scoring "bar" (Claude, 2026-12-04)

Wayne asked for starting values for the bar on the "shown" scoring items: how big a problem
has to be before it costs the player.

**STATUS (Wayne, 2026-12-04):** bars approved as starting values; judged per event; the store
manager only reacts if freight misses the stocking window. Filed in goals_and_scoring.md and
stores_and_warehouses.md. The simulator labels each event FREE / MINOR / MAJOR.

## How the numbers were found

1. **Noise floor from the simulator.** A good plan still has bad luck (traffic, slow docks).
   The careful plan (test_03) was run 40 times with different luck, and the two novice plans
   40 times each. The bar should sit above what a careful plan produces on most nights, and
   below what a sloppy plan produces.
2. **Real-world grace periods.** Grocery receivers give about 30 minutes: Albertsons/Safeway
   counts a delivery on time if it arrives within 30 minutes of the appointment, then charges a
   late fee; Bashas' DC and Best Buy use 1 hour. In for-hire trucking, 2 hours at a dock is the
   usual "free time" before detention pay, but that's carriers billing shippers; a company's own
   fleet should be held to much tighter numbers.

### What the 40 runs showed (minutes per event)

| Item | Careful plan | Novice plans |
|---|---|---|
| Dock waits | 0.7 a night; median 8, worst 17 | 1-2.5 a night; median 30-49, worst 78 |
| Early arrivals (15+ min) | none | 5-6 a night; median 32-48, worst 476 |
| Missed leave times (15+ min) | 0.9 a night; median 23, worst 35 | none (novices didn't set times) |
| Double booking | none | 1-3 a night; median 254-505, worst 516 |
| Over receiving room | none | 1 a night, 2-3 pallets over |
| Door waits | none | none (doors are rarely the squeeze at level 1) |

## Proposed starting bars

Each item has three bands: **free** (shown, costs nothing), **minor** (small deduction), and
**major** (full deduction). Per event, unless noted.

| # | Item | Free up to | Minor | Major | Why |
|---|---|---|---|---|---|
| 12 | Dock waits | 20 min | 20-45 min | over 45 min | Careful plan's worst was 17; novices start around 30 |
| 13 | Door waits | 15 min | 15-30 min | over 30 min | Your own warehouse; a plan shouldn't stack trucks at doors. No test data yet |
| 14 | Early arrivals | 30 min | 30-90 min | over 90 min | Matches the 30-min grocery grace; hours-long waits (night truck at a day store) are major |
| 15 | Over receiving room | 2 pallets | 3-5 pallets | 6+ pallets | The slower unload already costs time; small overs are normal |
| 16 | Missed leave times | 30 min | 30-60 min | over 60 min | Careful plan's p90 was 31; the 30-min grace again |
| 17 | Double booking | 15 min | 15-60 min | over 60 min | Any planned double booking is a planning error; novices run hours |

### Fault rule for every item (same as the overtime-cover rule)
- Judge the item on the **plan** (average times): that's what the player could see.
- Problems that only appear because of the night's delays get a looser bar: **double the
  free amount** (e.g. a dock wait caused only by delays is free up to 40 minutes).

### Existing "slight" values, kept as they are
| Item | Value | Status |
|---|---|---|
| Early-arrival flag shown | 15 min | in use |
| Cold-freight grace before midnight | 15 min | decided 12/4 |
| TIGHT warning | within 15 min of a deadline / trailer return | decided 12/4 |
| Trailer-return slack warning | 30 min | decided 12/4 |
| Idle allowance (drivers on overtime) | 1 hour per driver | playtest number |
| Overtime an idle driver could cover | under 30 min a night = slight | playtest number |

## Check: does a careful plan stay under the bar?

With these bars, the careful plan's 40 nights would show:
- Dock waits: all free (worst 17 < 20).
- Missed leave times: about 1 night in 10 crosses 30 minutes (minor), never major.
- Everything else: free.

The novice plans land mostly in minor and major on dock waits, early arrivals and double
booking, which is what we want.

## Open questions for Wayne

1. Do 20 minutes at a store dock and 30 minutes early sound right from your Safeway days?
2. Should minor/major be per event, or a total for the night (e.g. dock waits over 60 minutes
   in all)?
3. Should a store's manager react (trust, complaints) to long dock waits, even when the
   score doesn't count them?

## Sources

- [Albertsons/Safeway Vendor Compliance Program FAQ](https://suppliers.safeway.com/docs/VendorComplianceProgram_FAQ.pdf)
- [Bashas' DC inbound performance improvement program](https://www.bashas.com/inboundperformanceimprovementprogram_bashasdc_aug2012_ada/)
- [Best Buy DC appointment FAQ](https://partners.bestbuy.com/applications/jda-user-guide-faq)
- [OTIF: how to meet delivery appointments (SPS Commerce)](https://www.spscommerce.com/community/articles/otif-how-to-meet-delivery-appointments)
- [FMCSA: impact of driver detention time](https://www.fmcsa.dot.gov/research-and-analysis/impact-driver-detention-time-safety-and-operations)
- [Driver detention study (Heavy Duty Trucking)](https://www.truckinginfo.com/news/truck-driver-detention-study-shows-some-improvement)
- [Driver detention time creeps upward (Transport Topics)](https://ttnews.com/articles/driver-detention-time-creeps-upward)
