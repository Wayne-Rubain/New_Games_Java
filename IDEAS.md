# New_Games_Java: game ideas (not a design yet)

Saved 2026-12-02. Wayne said: save the ideas, don't write a design yet.

## Platform note

Target phones and PC. libGDX builds one Java codebase to Windows, Android and web.
Swing (what Hearts uses) does not run on phones. Tap-friendly, turn-based games fit best.

## Leading idea: Spades with grudge-holding AI characters

### Market research (2026-12-02)

- Lots of Spades apps exist: MobilityWare, Spades+, Blackout Lab (4.8 stars),
  Fuzzy's Spades, NeuralPlay "Spades - Expert AI" (6 levels, shows where your play
  differed), Spades Online, Spades Royale (video chat).
- Only trash talk found: BooksMade Spades, and that is league chat between people.
  One review says the computer players "talk smack", but the app doesn't list it.
- Recurring player complaints:
  1. Dumb partners: overbid, don't cover a partner's nil, cost the game.
  2. Bots seem to sabotage you ("intentionally will bag & set you").
  3. Bots seem to see your hand (developers deny it).
- GAP: no Spades app (or any card app found) has named AI opponents with
  personalities that remember you between games. Everyone offers difficulty levels only.

### Why Spades suits grudges better than Hearts

- Partnership: you can hold a grudge against your own partner, not just opponents.
- Public bidding: everyone sees who overbid, who busted a nil, who sandbagged.
- Clearly personal plays: setting a nil on purpose, forcing bags on a team near
  the 10-bag penalty, trumping your partner's winner.
- Revenge as strategy: "you set my nil last game" leads the bot to target your nil this game.
  Turns the "bots sabotage you" complaint into the open, explained selling point.
- No official rulebook, so house rules vary (blind nil, jokers, bag penalties).
  Characters could each insist on their own house rules.

### Reuse from Hearts_2

Trick-taking engine, roster AI, stats. New work: bidding, partnerships,
nil handling, grudge memory that lasts between games.

### Open questions

- Did any of the Safeway lunch-table co-workers (1984-87) play Spades? Natural first characters.

### References

- Rule variants: https://pagat.com/invented/spades_vars.html
- https://en.wikipedia.org/wiki/Spades_(card_game)

## Other ideas brainstormed (2026-12-02)

1. Original card game with AI personalities (this became the Spades idea).
2. Warehouse dispatch puzzle: route trucks to stores with limited trucks, capacity,
   time windows; rush orders and breakdowns. From Wayne's Safeway logistics years.
3. Batch job scheduling puzzle: jobs with dependencies and run times, finish before
   the batch window closes; bad schedules cause abends/deadlocks.
4. RV road trip roguelite: fuel, money, battery, water; daily route choice;
   breakdowns, campground fees, weather, cell dead zones.
5. Solitaire-style card puzzle with one new twist.

## Batch scheduler puzzle: on-call team mechanic (Wayne's idea, 2026-12-02)

When a job abends or has a JCL error, you page the on-call person to fix it.
You know the on-call schedule ahead of time, and the people range from really
good down to just OK. You schedule the nightly run around who is on call.

Fleshed out in discussion:
- Each on-call person: skill (fix right the first time, or a bad restart),
  response time (answers in 2 min or 20), specialties (DB2, JCL, CICS, tape),
  and personality.
- On-call shifts change during the night (e.g. strong person until midnight,
  weaker one after). Put risky jobs where the strong person covers them.
- Paging is a cost: page someone too often and their mood and speed drop.
- Fixes take game time; a bad fix can cause a second abend or a wrong restart.
- Characters and grudges can carry over between nights, like the card game AIs.
- Natural progression: early levels with a good team, later levels with a
  holiday weekend roster of "just OK" people.
- Between nights: trade shifts, or train a weaker person (e.g. on JCL) so they improve.
- Character source: on-call people Wayne worked with (CBP, Ameritas, M&T),
  names changed. Wayne liked all of these ideas (2026-12-02).

### Base batch puzzle (from first pass)

- Night batch window 6 PM to 6 AM, online regions up at 6 AM.
- Jobs show run time and needs (initiator, tape drive, DB2 table); dependencies
  (EXTRACT before PAYROLL before REPORTS); limited initiators and tape drives.
- Drag jobs into a timeline (sideways Tetris feel).
- Conflicts: two jobs updating the same DB2 table deadlock.
- Live problems: S0C7 from bad data, tape mount waits, a job running double time.
- Three-star scoring: finish early, fewer resources, no abends.
- Flavor: JCL names, return codes, abend codes, the 3 AM phone call.
- Competition: no game like it found. Easiest to build (grid/timeline, tap-friendly).

## Truck route dispatch puzzle (discussed 2026-12-02)

- You run dispatch at a grocery warehouse; stores send orders; you choose which
  truck goes where, in what order, how full.
- Sample level: map with warehouse + 8 stores, 3 trucks with capacity limits,
  delivery windows (dairy before 7 AM), refrigerated truck for some loads.
  Draw routes with your finger, load each truck.
- Trade-offs: full truck saves trips but risks late deliveries.
- Live problems: rush order, breakdown mid-route, snow closes a road, store
  refuses a short load.
- Flavor: Wayne's Safeway years, set in the 1980s: paper manifests, CB radio, no GPS.
- Competition: Route! (minimalist route puzzles with time windows), Parcel
  Delivery Simulator (mobile Jan 2026), Cargo Flow 3D. The 1980s grocery angle is open.
- Harder build than the batch puzzle: map, route drawing, animated trucks.
- Shares a core with the batch puzzle (limited resources, deadlines, live
  problems); one puzzle engine could run both, batch first.

### Wayne's revision: display boards, no map (2026-12-02)

No map needed. The game is a set of dispatch-office display boards:
- Planning board (start of shift): trucks, warehouse loads, store stops.
- In-route board: each truck with distance, ETA, next planned stop, etc.
- Truck detail: pull up an individual truck; shows service issues.
- Service board(s): limited service vehicles (tow trucks, tire service, etc.)
  to send to trucks with problems. Different boards for different info.
- Store status board: all stores at once, plus an individual store view.
- Rule: a store can only take one truck at a time. If two arrive together, the
  second one stacks up (waits), which costs time and throws off later ETAs.
  Same principle as two batch jobs on one DB2 table. Delays ripple: one late
  truck makes the next one wait, which misses its window, and so on.
- Individual store view: dock status (free / unloading / trucks waiting),
  next truck due + ETA, delivery window, what the store is short on.
- Stores can differ: small store with one dock; bigger stores opened at later
  levels may have two docks. (Wayne confirmed this is the idea, 2026-12-02.)

Status 2026-12-02: Wayne thinks the list is good and will decide which game
to build first.
- Routes are known/fixed, based on where the stores sit relative to each other.
- Progression: new stores open, new warehouses, new types of delivery as levels go up.

Discussion notes:
- Much easier to build than a map: boards are tables and text, close to the
  batch scheduler's screens. Same engine for both is now very realistic.
- Fits the 1980s dispatch office look (split-flap / chalkboard / green-screen boards).
- Possible additions: drivers as characters (fast/reliable, takes the long way,
  coffee stops), like the on-call people; driver hours limits.

## Second candidate: Bid Whist (researched 2026-12-02)

### The game

- Partnership trick-taking, 4 players, usually 54 cards (two jokers are the top trumps).
- Bids are 3 to 7 "books" plus uptown (high wins), downtown (low wins) or no trump.
  A 7 bid is a "Boston"; taking all tricks is "running a Boston".
- Winning bidder takes the 6-card kitty and discards 6. Reneging costs 3 books.
- Deep roots in African-American culture: family reunions, holidays, railroad
  porters and waiters playing at night. Clubs and tournaments nationwide.
- Table culture is LOUD: trash talk "is king" (NPR), victory dances, cards slammed
  and thrown. Trash talk is part of the game itself, not an add-on.

### Apps that exist

- NeuralPlay "Bid Whist - Expert AI" (4.5-4.7 stars): most options and reviews.
  Complaints: computer bidding feels stacked; partners outbid each other.
- Coppercod Bid Whist (Android 4.6, iOS 4.7 on ~1,100): AI sometimes bids poorly;
  developer admits no-trump AI is weak.
- Anshar Labs Bid Whist: AI "needs some work".
- Bid Whist Plus (~3,600 ratings): online play with people, glitches.
- Fewer apps than Spades, and the AI is weaker. No personalities or trash-talking AI found.

### Spades vs Bid Whist for grudges

- Both: partnership, public bidding, personal plays.
- Bid Whist adds: trash talk is already expected at the table, Boston bragging,
  uptown/downtown/no-trump calls give characters strong habits (the one who always
  goes downtown), kitty, and reneging accusations.
- Spades: bigger audience, more apps to compete with.
- Bid Whist: smaller audience, less competition, weaker AI out there.
- Possible: one engine, both games. Both are 4-player partnership bid-and-trick games.

### Character source: Wayne's family (2026-12-02)

The Safeway lunch-table co-workers did not play Spades or Bid Whist. Wayne's family did:
his mother, her siblings and other relatives were big Whist players. Model the
characters on them, the way the Hearts roster is modeled on Safeway co-workers.
Collect one family member at a time: play style, table talk, habits, grudges.

Confirmed 2026-12-02: the family played BID WHIST (uptown, downtown, jokers),
with lots of trash talking and "some slams" (Wayne's words).
Wayne only watched, never played. He is asking family for input on the
different player styles, and he needs to refresh his memory on the rules.
Bid Whist is the game to build first.

### References

- https://www.pagat.com/auctionwhist/bidwhist.html
- https://en.wikipedia.org/wiki/Bid_whist
- https://www.npr.org/transcripts/90828084
