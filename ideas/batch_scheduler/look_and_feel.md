# Look and feel

## Style (Wayne, 2026-12-05)
- [decided] Green screen plus paper: 3270-style console and job cards, with paper touches
  (run book pages, shift log, green-bar printout, pager, sticky notes, rubber stamps).
- [decided] A high-contrast option.
- [idea] Wayne's concern: old-school players will understand and like the green screen, but the
  younger crowd may not get it or like it.
- [decided] Try the truck game's blend too, to see what we get (it looks great and has a good
  feel on the truck game).

## Mock-ups (Claude, 2026-12-05)
Design canvas "Batch Scheduler: Planning Screen Looks":
https://claude.ai/artifact/MqL6nPzfgzEis3uiiiCNfM (private to Wayne's claude.ai account).
Same planning screen (Thursday month-end night, 1987) in three looks:
- A. Green screen + paper (3270 panel with COMMAND line and PF keys, green-bar deadline
  printout, run book page, trainer sticky).
- B. High-contrast option of A (black on white, bold, larger plain mono font; same layout).
- C. The truck game's blend (navy header, orange stripes, folder tabs, stamps, sticky).
Trainer name "Doris" is a placeholder.

Console (run phase) mock-ups added 2026-12-05 (Wayne asked to see the console), second row:
- Console, green screen + paper: queues (running/waiting/held), console log with color-coded
  messages and the abend line in reverse red, COMMAND line + PF keys; paper cards for the abend,
  live deadlines, tape mounts, on-call; trainer sticky.
- Console, blend with a green-screen log: the truck blend layout, only the log stays green screen.

## Look picked (Wayne, 2026-12-05)
- [decided] The truck game's blend for the planning screen (and the other boards).
- [decided] The console (run phase) uses the GREEN SCREEN + paper version (the first console mock-up).
- [decided] Chart text must be easy to read. Wayne had a hard time reading the text in the shaded
  timeline bars on the blend. Fixed in the mock-up 12/5: taller bars, 13px bold text, darker
  fills with strong contrast, solid (not striped) hold bars, white gaps between bars, labels only
  where they fit (the real game shows the job name on hover/tap for narrow bars).
- [idea] The high-contrast option still applies to every screen (accessibility setting).

## Truck game charts (Wayne, 2026-12-05)
- [decided] The truck game's timeline charts are fine as they are: no text on the bars, and a
  color legend below. The readability fix above is for the batch game, which puts job names on bars.

## High-contrast timeline fix (Wayne, 2026-12-06)
- Wayne couldn't read the text on the high-contrast timeline bars (10px text on 18px bars, striped holds).
- Fixed: 26px bars, 14px bold text, 2px white gap between bars, solid light-gray holds with black text,
  bigger tick and legend text. A bar shows its full label only if it fits, else just the job name,
  else no text (the legend explains the color, like the truck charts).
- RULE for every chart in every theme: text on a bar is 13px+ bold and only drawn when it fits.

## Switching the look during the game (Claude decision, 2026-12-06; Wayne asked)
- [decided] Players can switch the look any time from Settings (pause menu): standard (blend + green
  console), high contrast, plus text size (normal / large). The change applies at once; no restart.
- Rule that keeps it from making the game harder: every look shows the SAME information in the SAME
  place. Only colors, fonts and sizes change. No look hides a number, a warning or a deadline.
- Color is never the only signal: late/tight/OK also have a word or stamp, critical path also has a
  thicker line, abends also say ABEND. Then color-blind players and high contrast lose nothing.
- Build cost: every screen draws from one theme table (as the canvas mock-ups already do with
  theme=green/contrast), and every screen is checked in every look before it ships.
- Scores are the same in every look; no bonus or penalty.
