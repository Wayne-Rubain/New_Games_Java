# Technology and platform

## [decided] Godot 4 with C# (Wayne, 2026-12-03)

Wayne: "add C# to the truck game notes, and all the reasoning above as well, it sounds really
sound and solid." Working model: Claude writes the code, Wayne directs, reviews and playtests.
Still to do when the design is ready: prototype one screen (the fleet board) in Godot + C# so
Wayne can see how it feels before committing the whole game to it.

### Why not just Java or Python

The game is mostly screens: fleet board, warehouse and store boards, In box, night timeline,
map, scorecards. With Claude coding, typing speed matters less than how well each tool builds and
polishes lots of live-updating UI.

| Option | Good | Bad |
|---|---|---|
| **Godot 4** (chosen) | Built-in UI system (tables, panels, tabs, tooltips, scrolling lists) suits board screens; free; exports to Windows, Mac, Linux, phones; Steam support via a well-used plugin (GodotSteam) | A new tool; some layout is done in Godot's visual editor, which Wayne may click through now and then |
| Java + libGDX | Same language as Hearts; Hearts' packaging/Steam lessons carry over; phones possible | UI building more manual, screens take longer to look polished |
| Python (Pygame/Arcade) | Wayne knows Python; fast to prototype | Weak UI tools for board-heavy screens; clunky Steam packaging, antivirus sometimes flags packaged files; few commercial games use it |
| Unity (C#) | Very capable, big community | Heavy for a 2D board game; its 2023 licensing changes made small developers wary |

Reasons that favored staying in Java (weighed, not chosen): one language and one shipping
pipeline for both games; could share Hearts' UI work if Hearts moves to libGDX. The truck game
has no code yet, so going fully Godot costs no port; two stacks for two games is a fair trade.

### Why C# over GDScript

Godot's two real choices are GDScript and C#. Claude first leaned GDScript (it reads like Python),
then switched to C# after weighing what this game does:

| | GDScript | C# |
|---|---|---|
| Reads like | Python | Java (very close) |
| Speed | Slower | Several times faster |
| Error checking | Types optional; more mistakes show up only when the game runs | Strict types catch mistakes before it runs |
| Testing logic outside Godot | Awkward | Easy (standard unit tests, like Hearts' AllTests) |
| Exports | Everywhere, including web | Windows, Mac, Linux, Android, iOS; no web |

- **The simulation is the heavy part:** route planning, load timing, breakdowns, and grading the
  player's shift against the AI's best plan are real number crunching; C# runs it faster.
- **Test like Hearts:** the simulation runs headless, thousands of seeded shifts at a time, with
  A/B tests like the Hearts AI tuning.
- **Wayne can review it:** C# is close to Java.
- **No web version costs nothing:** the target is Steam on PC, phones maybe later.
- GDScript is still fine for small screen glue (button handlers) if it ever helps; the core is C#.

### Structure (Claude)
- Simulation core = pure C# with no Godot dependency (trucks, drivers, loads, stores, clock,
  events, scoring, the optimal-plan grader). Unit tested and runnable headless.
- Godot = display and input only (boards, map, timeline, In box), reading from the core.
- This is the same "single engine" line Hearts_2 needs (logic separate from display).

### Optimal-plan engine (Claude, to confirm)
The earlier estimate (estimate_2026-12-03.md) assumed jsprit, a Java routing library. For C#, the
likely replacement is Google OR-Tools, whose routing solver handles vehicle routing with
time windows and has a .NET API. To check when the grader is designed.

### Look and feel (Wayne, 2026-12-05)
- [decided] The look must be polished. An 1980s look is good if it still looks polished; the
  style will be played with.
- [decided] Screens should be very functional, stylish, and fun to work with. Same for the
  memo screens.
- [decided] The style direction is the blend (Wayne, 2026-12-05): a clean, modern layout with
  80s stripes (look C) plus paper touches from look A: typewriter labels and folder tabs,
  rubber-stamp TIGHT/OK marks, Pops on a yellow sticky note, red START NIGHT. Mock-ups of all
  four looks (A paper, B amber terminal, C modern, D the blend) are on a Claude design canvas:
  https://claude.ai/artifact/ETV11w11V4DBhU2rXvepPJ (private to Wayne's claude.ai account).

### Lessons from the simulator for the build (Claude, Wayne approved 2026-12-05)
1. **The Python simulator is the spec.** The test plans and saved reports in playtests/sim
   become golden tests: the C# core runs the same plans with the same seeds and must match
   the Python reports. The test plans carry straight over.
2. **The core runs step by step, not a whole night at once.** It advances the clock in small
   steps (the 1x/2x/4x speeds), accepts plan changes mid-night (breakdowns, reroutes), and
   takes events as they happen. Built in from the start; the biggest core design decision.
3. **Same seed + same player moves = same night.** Replay (screen 9b) just reruns the night;
   save files work the same way. Nothing extra has to be recorded.
4. **Pops' plan: port the simple search first.** The trial-and-error search in
   playtests/sim/pops_plan.py found Night 1's plan in seconds. Port it first; bring in
   OR-Tools (above) only if the bigger levels outgrow it.
5. **Prototype the planning screen (screen 5), not the fleet board.** It's where the player
   spends most of the time and the hardest UI (run editing, trailer picker, timeline, live
   warnings). If it feels good in Godot, the rest will be easy. (Replaces "prototype the
   fleet board" at the top of this file.)
6. **PC first, phones later.** The boards are wide and packed; phones need their own layout
   (swipe panels), so that's a later port.

### Hearts_2 is staying Java (for context)
Godot can't run Java directly (it runs GDScript, C#, C++). For Hearts the recommendation is to stay
all Java (libGDX or JavaFX display): the tuned AI and its Java test tools are the product, and a
port would add ~80-150 hours. See Hearts_2 docs/estimate_to_market_2026-12-03.md, "UI technology
options".
