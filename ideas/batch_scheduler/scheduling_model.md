# How scheduling works (the plan)

## Priorities and holds (Wayne, 2026-12-05)
- [decided] The player schedules by setting **priorities and holds**, not by placing every job:
  - stream/job priority order (who goes first when they compete for initiators or tape drives)
  - hold times ("not before 9 PM")
  - must-finish-by times (deadlines)
- [decided] Jobs start on their own when the jobs ahead of them are done and resources are free
  (the CA-7 way). The timeline shows the projected night; the player tweaks it.
- [decided] **Drag on the timeline is a shortcut or an override.** (Wayne's words.)

## What drag does (Claude's reading, to confirm)
- [maybe] **Shortcut:** dragging a stream or job later sets its hold time for you; dragging it
  ahead of another raises its priority. The timeline re-projects right away.
- [maybe] **Override:** the player can pin a job to start at an exact time, even if the normal
  rules would start it sooner or later (it still can't start before the jobs it depends on).
  Pinned jobs show a pin mark, and the trainer may comment if a pin costs time.
- [maybe] Pins count as a manual change in the shift log (Procedures bucket only if it breaks
  a rule, e.g. running ahead of a required backup).
