# Levels and progression

## Career ladder (Wayne, 2026-12-02)
- [idea] You start as a lower-level manager in charge of a couple of warehouses and maybe 10
  stores (exact number to be worked out later).
- [idea] As you get better, you move up the ladder and control more warehouses and stores.
- [idea] Moving up also gives more control over repairs and service vehicles (service_vehicles.md).
- [idea] Moving up lets you decide procedures (procedures.md).

## Number of levels (Wayne, 2026-12-03)
- [idea] About 10 levels: maybe 7 to reach Director of Distribution, then 3 at the director level.
- [decided] The ladder below is the starting point (Claude's table, Wayne approved 2026-12-03:
  "we can adjust as necessary"). Store counts and the trainer's last level are placeholders.

| Lvl | Title | Rough scope | Trainer |
|---|---|---|---|
| 1 | Assistant Transportation Supervisor | 2 warehouses, ~10 stores | Full guidance, free |
| 2 | Transportation Supervisor | ~15 stores | Offers less |
| 3 | Senior Transportation Supervisor | ~20 stores | Help on request, small penalty |
| 4 | Assistant Transportation Manager | 3 warehouses, ~30 stores | Help on request, bigger penalty |
| 5 | Transportation Manager | ~40 stores, service fleet | Last level the trainer can be called |
| 6 | Distribution Manager | 4 warehouses, ~50 stores | On your own |
| 7 | Regional Distribution Manager | Several areas, warehouse managers report to you | On your own |
| 8 | Director of Distribution (small division) | New warehouse/service center sites, hire/replace managers | On your own |
| 9 | Director of Distribution (growing division) | More stores opening, bigger budget | On your own |
| 10 | Senior Director of Distribution (largest division) | Whole division; pass a full year here to win | On your own |

- [decided] Levels 1-7 are hands-on dispatch; levels 8-10 are running people and sites (the
  upper management level below).
- [decided] Demotion instead of firing applies at levels 8-10 (goals_and_scoring.md).

## Upper management level (Wayne, 2026-12-03)
- [idea] At this level the player decides where new warehouses and service centers go as new
  stores open. Stores first grow in one direction; a new warehouse out there pays off in time
  and cost (stores_and_warehouses.md, Growth). New warehouses bring new sectors.
- [idea] The player manages the warehouse managers and gives them direction.
- [idea] The player may have to replace a manager who doesn't work out and find a replacement.
- [idea] As district manager, the player writes the weekly goals for the managers below them,
  the same kind of goals they got on the way up (Wayne, 2026-12-05; goals_and_scoring.md,
  Weekly goals). The ladder titles stay as they are; goal writing gets added at the right level,
  to be decided (Wayne, 2026-12-05).
- Claude suggestions, not decided:
  - [maybe] The player sees each manager's scorecard and picks their goals from it. Good goals
    (aimed at a real weak spot, reachable) make the manager improve; goals that are too hard or
    aimed at the wrong thing make things worse, and morale drops.
  - [maybe] The AI managers have personalities like the trainers: one responds to a push, one
    shuts down if pushed too hard, one meets the goal by cutting corners somewhere else.
  - [maybe] The player's own grade at this level comes partly from how their managers do.

## What changes as you progress
- [decided] Low-level players have fewer things to handle (for example, not all the maintenance
  work). Jobs get added as they gain experience and move up. (Wayne, 2026-12-03)
  Which jobs unlock at which level is to be worked out.
- [decided] Until a job is the player's, the trainer (the senior person mentoring them) handles
  it in the background. (Wayne, 2026-12-03)
- [decided] At the lower levels the trainer tells the player some of what they are doing in the
  background, so the player picks it up before it becomes their job. (Wayne, 2026-12-03)
- [decided] The directions/rules lay out what the player has to do at each level, so they know
  what's needed. (Wayne, 2026-12-03)
- [idea] Routes are known/fixed, based on where the stores sit relative to each other.
- [idea] New stores open, new warehouses, new types of delivery.
- [idea] Bigger stores with two docks appear at later levels.

## Training wheels come off (Wayne, 2026-12-03)
- [idea] At the lower levels the player gets a rough estimate of the optimal resources, almost
  like being trained by the person they are replacing.
- [idea] As they progress, the estimate goes away and they have to figure it out on their own.
- [idea] When the player first starts out, the person training them gives suggestions about
  warehouse loading, route planning, and how to handle service issues. (Wayne, 2026-12-03)

## Difficulty settings (Wayne, 2026-12-03)
- [decided] The game has difficulty settings, e.g. novice, normal, expert (names and count to be
  worked out). Separate from the career levels.
- [decided] Each difficulty has a different trainer:
  - Novice: very easy-going and knowledgeable.
  - Normal: well balanced.
  - Expert: difficult, not helpful.
  (More difficulties/trainers possible.)
- [decided] (Wayne, 2026-12-05) Order sizes through the week: at the lower levels the nights are
  fairly normal, no big surges. Expert brings bigger swings night to night (surges and dips) to
  challenge the player, since Monday's orders set the week's start times.
- [built 12/6] A Normal / Expert switch on the Week schedule tab (Monday only): expert = orders
  swing up to 30% a night, one heavy night (+25%), about twice the call-ins. The roster and
  trainer stay the same for now (the expert trainer, Dale P., is not in the game yet).
- [built 12/6, Wayne OK'd] On an expert week **Dale P.** replaces Pops on every sticky note (plan tips,
  radio calls, after-shift, week review) and the button says "Ask Dale". Dale gives one short tip
  that says what's wrong, not how to fix it; asked again he says "Figure it out. That's what they're
  paying you for." He never reminds you about the C102 late order (the one thing that matters), and
  on a road delay he won't recommend a swap ("Your call."). The house target keeps the name
  "Pops' plan" on every level. Marge K. (normal) is not in the game yet: normal weeks still get Pops.

## The three trainers (Claude suggestion, Wayne approved 2026-12-03)

| Difficulty | Name | Personality | Sounds like |
|---|---|---|---|
| Novice | Frank "Pops" C. | 30 years on the dock, retiring this year, in no hurry. Patient, explains why, a story with every tip | "Kid, Store C102's crew moves like molasses. Give 'em an extra half hour and you'll sleep fine." |
| Normal | Marge K. | Sharp and fair. Gives the facts, lets you make the call, tells you straight after the shift how it went | "Store A107 has a heavy produce order. Your call how you cover it." |
| Expert | Dale P. | Passed over for your job and still sore. Short answers, sometimes leaves out the one thing that matters | "Figure it out. That's what they're paying you for." |

- [decided] Each changes how the game plays, not just the talk:
  - Pops volunteers tips, catches load mistakes before trucks leave; his suggested plan is generous.
  - Marge gives tips only when something is really wrong; her plan is accurate but bare.
  - Dale gives no tips unless asked, and sometimes not even then; his plan is right but tight.

## The trainer (Wayne, 2026-12-03)
- [decided] The trainer fades out gradually, not all at once.
- [decided] The trainer is a character (name and personality to be worked out).
- [decided] Beginner level: the trainer offers suggestions and guidance on their own, no penalty.
- [decided] As the player moves up, the trainer offers less on their own.
- [idea] The player can still request help, up to a certain level. Asking costs a small penalty
  at the lower levels, and a higher penalty as the player moves up.
  (Which level ends the calls, and the penalty sizes, to be worked out.)
