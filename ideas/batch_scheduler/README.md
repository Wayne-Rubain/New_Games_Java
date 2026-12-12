# Batch Scheduler (working title): idea notes

A night-shift batch scheduling game set in a mainframe data center. Same note system as
ideas/truck_dispatch: Wayne's ideas collected as he thinks of them; Claude's suggestions marked
"(Claude)" until Wayne approves them.

## Tags

Put one tag at the start of each idea:
- `[idea]` new, not settled
- `[maybe]` interesting, unsure
- `[decided]` Wayne has settled it
- `[dropped]` decided against (keep it, with the reason)

## Files

| File | What goes there |
|---|---|
| 00_inbox.md | Quick thoughts; sort into topic files later |
| setting.md | The company and its sector (player picks from several sectors) |
| scheduling_model.md | How the player schedules: priorities, holds, drag shortcut/override |
| era_and_history.md | 1983-Y2K career timeline, intro history, year cards |
| look_and_feel.md | Green screen + paper, high contrast, mock-up canvas link |
| levels/level_01.md | Night 1 for the bank: resources, deadlines, job network, light choices (draft) |
| data/night_01_jobs.csv | Night 1 job list (draft; open in Excel, save as CSV) |
| research_2026-12-05_bank_batch.md | How 1970s-80s banks really ran the night: checks/Transit, ACH tapes, memo posting, ATM stand-in, overdraft list, microfiche |
| levels/level_02.md + data/night_02_jobs.csv | Night 2 (Tuesday): fog delays the Fed ACH tape, S0C7 in posting, player sets priorities |
| screens/night_01_screens.md | Night 1 screen spec; mock-ups in screens/canvas/ and on the design canvas |
| levels/level_03.md + data/night_03_jobs.csv | Night 3 (Wednesday): player sets holds; Ashford Mills payroll tape + cutoff; printer jam |
| levels/level_04.md + data/night_04_jobs.csv | Night 4 (Thursday): change log + backout, tape drive down, backup on-call, forms run out |
| levels/level_05.md + data/night_05_jobs.csv | Night 5 (Friday): Friday deadline sheet, out of balance with approval, weekly jobs due, solo after 11, week report + promotion |
| review_2026-12-12_fun_and_playability.md | Claude's review after Level 1: where it stands, the "training course, not yet a game" risk, 10 fun ideas (machine room + tape-tap, event deck, dilemmas, sound, on-call goodwill, stars, morning after, war stories, upgrades, famous nights), next steps, 4 questions |
| sim/ | Night simulator (JavaScript, one engine for checks and the prototype): node sim/check_nights.js checks Level 1's timelines; findings in sim/README.md, full tables in sim/report.md |
| prototype/index.html | Throwaway browser 'fast night' (Night 2): machine room, tap-to-mount, event deck, sound, S0C7, stars. Live: https://claude.ai/artifact/8QfMQxr2Q46GEJN3G5DhsC |
| job_names.md | 8-character job name pattern (PDDAD030) and the old-to-new table |
| levels.md | Starting role, career ladder, what unlocks when |
| research_2026-12-05_deep_dive.md | Claude's deep dive: similar games, structure, objective, what the player schedules, info needed, screens, UI/engine reuse from the truck game (suggestions, not approved) |

More topic files (jobs_and_streams.md, people_and_on_call.md, events_and_abends.md,
goals_and_scoring.md, levels.md, screens/) get added as Wayne decides things, the same way
the truck game grew.

## Design rule (Wayne, 2026-12-05)
- [decided] This is a game simulation: where real life could go either way, we choose what makes
  the game more challenging and fun. Research informs; it doesn't decide.

## Background

- First noted in IDEAS.md (2026-12-02): batch scheduling puzzle plus Wayne's on-call team
  mechanic (page on-call people of varying skill to fix abends and JCL errors).
- 2026-12-05: Wayne asked for a deep dive and wants the game to follow the truck game's
  approach where it makes sense.
- Character rule carries over from the truck game: normal American first name + last initial;
  positive nicknames only.

## Build order (Wayne, 2026-12-05)
- [decided] Truck game first, then the batch game. Batch design notes and mock-ups continue in the
  meantime; building starts after the truck game is playable.
- [decided] Wayne may jump back and forth between the truck game, the batch game and Hearts,
  especially while Claude is doing long coding work.
