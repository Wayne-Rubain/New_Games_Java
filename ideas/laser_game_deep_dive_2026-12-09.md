# TOP PICK: Laser Strategy Game, Deep Dive (12/9/2026)

Wayne: "The one game I was trying to remember was laser chess, I loved that idea for a game ever since I first saw it. Put this game at the top of the list."

Working title only: **Beamline**. The final name needs a trademark search; see section 5.

---

## 1. History

| Year | What | Notes |
|---|---|---|
| 1987 | **Laser Chess** by Mike Duppong, in COMPUTE!'s Atari ST Disk & Magazine | Won COMPUTE!'s programming contest ($5,000 by most sources). Written in Modula-2. Ported within months to Amiga, C64, Apple II and Atari 8-bit as type-ins. Many fan remakes since, including "Advanced Laser Chess" with a bigger board. |
| 2005-2007 | **Khet** (physical board game with real lasers) | Invented by Michael Larson (UCCS professor) and two Tulane students, Luke Hooper and Del Segura. Patent US 7,264,242 "Light-Reflecting Board Game," filed Feb 2006, issued Sep 2007. |
| 2012 | Khet patent suit vs MGA's "Laser Battle" | A jury found infringement and awarded about $1.6M. MGA argued the Atari "Laser Chess" made the patent obvious and lost. |
| ~2014 | **Khet 2.0 on Steam** (BlueLine Games, licensed) | 89% positive of 117 reviews; a $1.99 beam-splitter add-on. Also iPhone/iPad/Android apps. Reviewers loved it, but it's an older, small release. |
| 2017 | ThinkFun takes the license and sells the board game as **"Laser Chess"** | ThinkFun also sells **Laser Maze**, a popular solo laser-puzzle toy. |

**What this tells us:** the idea has lasted about 40 years. It won a contest in 1987, became a patented toy that people sued to protect, and still sells in stores. Yet there's **no modern, polished digital version** on Steam or phones. The licensed Khet app is old and small. The space is open.

---

## 2. Rights: are we clear?

| Item | Status | What we do |
|---|---|---|
| **Khet patent US 7,264,242** | **Expired** (Google Patents: "Expired - Lifetime," anticipated expiration Feb 13, 2026). Its claims were for a *physical* board with laser emitters, buttons and mirrored pieces. | Clear. The attorney confirms at the pre-launch check. |
| Other laser-game patents | Google Patents searches for Innovention Toys, Deflexion, ThinkFun laser, and newer laser/mirror board-game patents found nothing active that covers a digital mirror-strategy game. | Do a fresh check before launch. |
| Duppong's 1987 program | Copyrighted code and text | Never use its code, text or art. The rules idea is free. |
| Names "**Laser Chess**," "**Khet**," "Laser Maze," "Laser Battle" | Product names (ThinkFun shows "Laser Chess™") | Never use any of them. Our own name. |
| **Look** | Khet's look: Egyptian theme, pyramids, Sphinx, Pharaoh, red vs silver | **Avoid the Egyptian theme entirely** and design our own pieces. This is the Tetris lesson: same idea fine, same look not. |

Bottom line: **we can make a laser-reflection strategy game.** The idea is free, the patent is expired, and we steer clear of the names and Khet's look.

---

## 3. My view: why it's a strong pick

1. **Wayne's passion.** He has loved it since 1987. That matters over a long build.
2. **The hook explains itself.** Fire a beam, watch it bounce, see what it hits. That one moment sells the game in a 10-second store video.
3. **Open market.** No current hit; only an aging licensed port.
4. **Fits all three platforms.** Turn-based, tap a piece, tap to rotate, tap to fire. Works on a phone, plays well on a tablet, looks great on PC.
5. **Reuses what we've built:**
   - Hearts' AI personalities become laser opponents with styles.
   - The truck game's coach character could teach the game.
   - Godot + C# is already our toolset.
6. **The code is manageable.**
   - Beam tracing on a grid is simple and exact (no physics engine).
   - A good AI is the main work: game-tree search with an evaluation function, like chess engines but smaller.
7. **Two games in one.** A head-to-head strategy game *and* a solo puzzle mode ("one shot to hit the target"). Laser Maze proves people buy the puzzle side on its own.

**Risks to manage:**
- Strategy games against AI need a *good* AI, or it feels too easy or unfair. That's the biggest single work item.
- Two-player is best online, and online play is shelved (Wayne's call). So the game must stand on solo play: AI opponents, puzzle campaign, daily puzzle, and pass-and-play on one device.
- It must not look like Khet.

---

## 4. Design sketch (ours, original)

### The big differentiator: a hex board (proposal)
- A **hexagon board** with mirrors at 60-degree angles. Beams travel in 6 directions instead of 4, so the geometry, the look and the strategy are all new.
- Nothing in the Khet or Duppong line plays on hexes. It makes our game clearly *ours*, visually and legally.
- Fallback: an 8x10 square board with our own piece set, if hex play-testing shows it's too hard to read on a phone.

### Theme: SCI-FI (Wayne, 12/9: "I'm into sci-fi, star wars, star trek, etc.")
An original universe only: no Star Wars or Star Trek names, terms or ship looks. **DECIDED 12/9 (Wayne):**
- Setting: **Fleet Command** (rival star fleets in a nebula; the flagship is the king; ships are the pieces) for the main game, with **Station Siege** (break into a space station, hit its reactor core) as the puzzle campaign.
- Sides: **humans vs aliens.**
- AI opponents: rival fleet admirals with personalities.

Earlier options, before Wayne chose sci-fi:
- **Lighthouse keepers:** rival lighthouses on a rocky coast; mirrors and lenses; the "king" is each side's lamp.
- **Solar farm rivals:** sunlight beams, collectors, mirrors; bright and friendly.
- **Space salvage:** mining lasers, reflector drones, and a core to protect.

### Pieces (first draft, all ours)
- **Core:** your king. A beam hit loses the game.
- **Mirror:** one reflective side; the back is destroyed if hit.
- **Double mirror:** reflects on both faces; can't be destroyed by a beam.
- **Shield:** blocks beams from the front; destroyed from the sides.
- **Splitter:** splits a beam into two paths (late game or an unlock).
- **Emitter:** your beam source; it can rotate as a move.

### Turn
- Move one piece one space, or rotate it, then **your beam fires automatically**. This keeps every turn exciting and the game fast.
- Option to test: "fire" as a separate action, as in the 1987 game.

### Modes
1. **Vs AI:** 5 or 6 opponents with personalities, like the Hearts characters (the Sniper, the Turtle, the Trickster...), each with a difficulty and a style.
2. **Puzzle campaign:** "Hit the core in one shot," "Fire so the beam touches every target," "Win in 3 moves." 100+ hand-made puzzles in chapters, with stars for fewer moves.
3. **Daily puzzle:** the same for everyone; share your result.
4. **Pass-and-play:** two people, one device.
5. **Later, only if Wayne wants:** online play (currently shelved).

### Build order
1. Core rules + beam tracing + pass-and-play, as a prototype in Godot C#.
2. Play-test hex vs square with Wayne.
3. AI search plus the first personality.
4. Puzzle editor (a tool for us) and the first 30 puzzles.
5. Art, theme, sound.
6. Android test build early (the reminder already on file).

**Effort guess:** a playable prototype in weeks; a sellable v1 in several months, with the AI and puzzles as the bulk.

---

## 5. Before we commit to a name
- USPTO trademark search, plus Steam, App Store and Google Play searches, for each candidate name.
- Candidates to check (rough): Beamline, Refraction Duel, Prism Wars, Lighthouse Duel, Bounce Point.

Sources:
- Laser Chess (Wikipedia): https://en.wikipedia.org/wiki/Laser_Chess
- MobyGames, Laser Chess 1987: https://www.mobygames.com/game/atari-st/laser-chess_
- ChessVariants, Laser Chess: https://www.chessvariants.com/programs.dir/laser.html
- Khet (Wikipedia): https://en.wikipedia.org/wiki/Khet_(game)
- Google Patents US7264242B2: https://patents.google.com/patent/US7264242B2/en
- Innovention Toys v. MGA (Fed. Cir.): https://www.courtlistener.com/opinion/1669005/innovention-toys-llc-v-mga-entertainment-inc/
- Khet verdict news: https://www.insurancejournal.com/news/west/2012/11/26/271633.htm
- Khet 2.0 on Steam: https://store.steampowered.com/app/312720/Khet_20/
- ThinkFun Laser Chess: https://legacy.thinkfun.com/products/laser-chess/
