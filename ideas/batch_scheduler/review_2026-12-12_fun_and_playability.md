# Deep dive: where the batch game stands and how to make it more fun (Claude, 2026-12-12)

Wayne asked: where are we on the batch scheduler, and how do we make it more fun, enjoyable and
playable? Everything below is a suggestion until Wayne decides. Nothing here changes a [decided] rule.

## Where it stands
- **Design only, no code yet.** Build order is decided: truck game first, then this one.
- **Level 1 (the trainee's week) is fully designed:** 5 nights, Monday March 7 to Friday March 11,
  1983, each with a level file, a job list (CSV) and screen mock-ups on the canvas
  (https://claude.ai/artifact/MqL6nPzfgzEis3uiiiCNfM, 6 pages, about 25 boards).
- **What each night teaches:**

| Night | Main event | Lesson |
|---|---|---|
| 1 Mon | Sort runs out of space (SB37), Doris walks you through it | Read the run book, fix a safe abend |
| 2 Tue | Fog delays the Fed tape; posting fails (S0C7) | Use the wait; page the right person; restart at the step |
| 3 Wed | Payroll tape is late; printer jams | Set a hold with a cutoff |
| 4 Thu | Last night's program change breaks; a tape drive dies; forms run out | Back out a change; work short-handed |
| 5 Fri | Transit out of balance; Doris goes home at 11 | Friday deadlines; get approval first; solo |

- **Solid parts:** the setting (a 1983 bank, built on research), the cast, 8-character job names,
  the scoring buckets, the 3 looks (switchable any time), the restart vs rerun danger ("posting the
  day twice"), and the week report with the promotion.
- **Not done:** no simulator (every timeline is checked by hand), no random events yet, and
  nothing past Level 1.

## The honest risk: a great training course, not yet a game
The truck review (12/12) found "too much like work." The batch game has its own version:
1. **Each night is a scripted lesson with one right answer.** Once you know "call Hal," Night 5
   is solved. Replay value is low, and a "replay the week with different draws" has no draws
   designed yet.
2. **Most of the night is watching bars move.** There are 1-2 decisions a night, then you watch
   the timeline. The run phase is 12 game hours long.
3. **Nothing to see or hear.** The most iconic part of a 1983 data center is missing: spinning tape
   reels, the chattering printer, the console beeping, paper piling up. Right now it's all tables
   and timelines.
4. **Jargon wall.** Veterans love SB37 and S0C7; puzzle players have never seen them. The plain-words
   layer handles this, as long as it stays first.
5. **Nothing to look forward to yet.** The ladder exists on paper; nothing to earn or unlock in play.

The good news: the bones are right. The niche is still empty (no game about the night batch run),
the decisions are real, and the people (Doris, Walt, Wanda, Hal) are already likeable. The fix is
**what the player does each minute of the run**, not the design so far.

## Suggestions, biggest payoff first

### 1. The machine room: make the night something you watch AND touch
- A live view of the floor beside the console: 4 tape drives with reels that spin when a job reads
  them, the printer with paper stacking up, the console, the operators.
- **Tape mounts become the player's quick action** (the real operator's job): a mount request lights
  up a drive, you tap the right tape from the rack. Fast = no delay. Slow = Joyce does it, a few
  minutes later. A 2-second action, a few times an hour.
- It's information too: you see at a glance which drives are free and which job is printing.
- Same idea as the truck pegboard: you can *see* the night move.

### 2. More small calls during the run (an event deck)
Today a night has 1-2 big events. Add 6-10 small ones, each a 10-20 second choice, drawn from a
deck so no two weeks are the same. Examples, all 1983:
- Console reply: "PCHKD010 WANTS TAPE 004417, REPLY U OR CANCEL."
- A job running twice its normal time: let it run, or cancel it as a loop?
- A programmer asks you to slip in a test job tonight. Yes costs time; no costs goodwill.
- A branch manager calls at 2 AM: is the report going to make the courier?
- Printer ribbon fading, a paper jam, the security guard wants the loading dock door.
- The big scripted lesson stays; the small calls are what make Tuesday different from last Tuesday.

### 3. Dilemmas, not traps
Keep one teaching moment per night, but give the big decisions **two defensible answers** with the
cost landing in different buckets. Night 3 example: hold ACH for the Ashford Mills payroll (the town's
paychecks on time, but a tight courier) or send ACH on time and run payroll as a second file
(safe deadline, angry mill, extra cost). Players argue about dilemmas; they forget traps.

### 4. Sound
A 3420 tape drive whirring and its vacuum column thunking, the line printer's chatter, the console
alarm, the desk phone, the pager beep, a coffee pot. Same Sound Test screen as Laser Fleet so Wayne
picks by ear. Cheap, and for veterans the sounds alone are the nostalgia.

### 5. On-call people with memory
- Walt answers fast if you only page him for real trouble; page him for something the run book
  covers and he's slower next time ("You read page 12?"). Lena's fast but a grump after 3 AM.
- **Goodwill** shows as a small face beside each name. Thank-you donuts on Monday win some back.
- Wayne's own on-call stories (names changed) are the gold here, same as the Hearts co-workers.

### 6. Short nights, stars on top
- **"Skip to the next thing"** button; aim for a night to take 15-20 minutes.
- **1-3 stars** lead the morning report (the buckets stay underneath). "Clean night" stamp for no
  abend mistakes. Personal best per night.

### 7. The morning after
The In box the next evening carries the story forward: the branch manager's thank-you, the VP's
memo about a late report, Wanda found the $1,212.40, the mill's payroll clerk sends cookies.
Consequences you can read make choices feel like they mattered.

### 8. Collectibles: Doris's war stories
Every abend type you handle right unlocks one of Doris's war stories (a short card with an old
photo-style picture): the night the A/C died, the tape that got loaded upside down. They fill a
binder in the menu. Veterans will collect them all; new players learn the history without a lecture.

### 9. Something to earn
- Upgrades bought with good nights: a second printer, faster tape drives, an extra operator,
  the cartridge drives of 1984.
- A **veteran skip**: "I've run a night before" takes a 2-minute Doris quiz and starts at Level 2.

### 10. Famous nights (short mode, demo and phone)
Standalone 15-minute scenarios: Month End, the Blizzard, Daylight Saving (2 AM happens twice),
Black Monday 1987, the Merger Weekend, and Y2K. Same night for everyone, stars to compare. These
double as the free demo.

## Not recommended now
- Editing JCL or reading real dumps (fun for 5 minutes, then work).
- More score buckets or more realism systems unless they show up as a quick event.
- Designing Level 2 nights before the fun loop is proven; the level structure can wait.

## Next steps (suggested order)
1. **Simulator for the 5 nights** (small, no screens): checks every hand-made timeline, the slack
   and the random run times. The truck game's simulator caught problems hand math missed.
2. **A "fast night" prototype** in the browser (the canvas can do it): Night 2 with the machine
   room, tap-to-mount, 6 deck events, sound, stars. One test: after one night, does Wayne want to
   play another right away? This is cheap and doesn't touch the truck-first build order, since it's
   a throwaway mock.
3. Then fold what works into the level files and design the event deck.

## Questions for Wayne
1. Does the machine room with tape-tap match the night you remember, or did operators mostly sit
   at the console?
2. OK to build the throwaway browser "fast night" now, before the truck game is done?
3. Stars on top of the grade: yes or no (same question as the truck game)?
4. One real story from your operator or on-call years we could turn into an event or a war story?
