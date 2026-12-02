"""Builds docs/libGDX_Guide_for_New_Games_Java.pdf (house style, ReportLab)."""
import os
import sys

sys.path.insert(0, r"H:\_Work_Files\Mainline\Claude_Code")
from pdf_style import (make_styles, make_doc, page_header_footer, h2, h3, body,
                       bullets, code_block, info_box, warn_box, ok_box,
                       data_table, small_gap)
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "docs", "libGDX_Guide_for_New_Games_Java.pdf")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

TITLE = "Java + libGDX: A Guide for New_Games_Java"
AUTHOR = "Prepared for Wayne Rubain"
USABLE = 7.3 * inch

s = make_styles()
for k in ("table_cell", "table_hdr", "table_cell_mono"):
    s[k].wordWrap = "CJK"


def cols(name, widths):
    total = sum(widths)
    assert total <= USABLE, f"{name}: {total / inch:.2f} in too wide"
    return widths


doc = make_doc(OUT, TITLE, AUTHOR, subtitle="What it is good at and how to get the most out of it")
st = []

st.append(Paragraph(TITLE, s["title"]))
st.append(Paragraph("What it is good at, what it is not, and how to design our games around it", s["subtitle"]))
st.append(Paragraph("December 2, 2026. Covers libGDX 1.14.2 (released May 2026).", s["doc_desc"]))

# 1
st += h2("1.", "The short answer", s)
st += body("The language is <b>Java</b>, the one you already write Hearts in. What changes is the "
           "<b>framework</b>: instead of Swing we use <b>libGDX</b>, a free, open source Java game "
           "framework. You write the game once and libGDX builds it for Windows, Mac, Linux, Android "
           "phones, iPhones and web browsers.", s)
st += info_box("Why not Swing? Swing only runs on a desktop computer. It cannot run on Android or "
               "iPhone. libGDX keeps you in Java and adds the phones.", s)

# 2
st += h2("2.", "What libGDX is good at", s)
st += data_table(
    ["Strength", "What it means for us"],
    [["One codebase, many platforms", "Bid Whist, the batch scheduler and the truck dispatcher each get "
      "one shared core. Small launcher projects wrap it for PC, Android, iPhone and web."],
     ["2D games", "Cards, boards, tables and status screens are exactly what it does best. "
      "Fast and smooth even on cheap phones."],
     ["Touch and mouse handled the same", "A tap and a mouse click arrive through the same code, so "
      "one input design works on phone and PC."],
     ["Scene2D UI toolkit", "Tables, labels, buttons, scroll panes, drag and drop. The display boards "
      "and the job timeline can be built from these."],
     ["Actions (animation)", "One line slides a card across the table, flips it, or shakes it. Good "
      "for dealing, slamming a winning card, and flashing an alert on a board."],
     ["Viewports", "Handles different screen sizes and shapes, from a phone held sideways to a "
      "large monitor, without rewriting layouts."],
     ["Saving data", "Preferences and JSON support make it easy to save stats, settings and "
      "the grudge memory between games."],
     ["Free and mature", "Apache 2.0 license, no fees or royalties, in use for over 10 years, "
      "large community and many examples."],
     ["Plain Java underneath", "Your game logic stays ordinary Java classes. Much of the Hearts "
      "engine thinking (tricks, AI roster, stats) carries straight over."]],
    cols("strengths", [2.0 * inch, 5.2 * inch]), s)

# 3
st += h2("3.", "What it is not good at (know this up front)", s)
st += data_table(
    ["Limit", "How we handle it"],
    [["No visual screen designer", "Screens are built in code, not drag-and-drop like WindowBuilder. "
      "Scene2D Table layout makes this manageable; it reads a lot like a grid."],
     ["iPhone builds need a Mac", "Apple requires a Mac to build and sign iPhone apps. Plan: PC and "
      "Android first, iPhone later if the game does well."],
     ["iPhone limits the Java version", "The iPhone backend (RoboVM) only understands Java 8 style "
      "code in the shared core. No 'var', records, switch expressions or newer APIs there."],
     ["Not a full engine like Unity", "No built-in level editor or physics-heavy 3D tools. We do "
      "not need them: our games are cards and boards."],
     ["Different from Swing", "It runs a game loop (redraws ~60 times a second) instead of waiting "
      "for events. Section 5 explains the change."]],
    cols("limits", [2.0 * inch, 5.2 * inch]), s)
st += warn_box("Rule of thumb: keep the shared core code to Java 8 language features. It costs little "
               "and keeps the iPhone door open. Desktop-only tools can use newer Java.", s)

# 4
st += h2("4.", "Platforms at a glance", s)
st += data_table(
    ["Platform", "How libGDX runs it", "What you need", "Our plan"],
    [["Windows / Mac / Linux", "LWJGL3 desktop backend", "JDK (you have 25)", "First target, used for development"],
     ["Android phones", "Android backend", "Android SDK (Android Studio installs it); $25 one-time Play Store account",
      "Second target"],
     ["iPhone / iPad", "RoboVM backend", "A Mac with Xcode; $99/year Apple developer account", "Later, if wanted"],
     ["Web browser", "GWT or TeaVM backend", "Nothing extra to play; good for sharing a demo link",
      "Optional, nice for testers"]],
    cols("platforms", [1.45 * inch, 1.5 * inch, 2.5 * inch, 1.75 * inch]), s)

# 5
st += h2("5.", "How a libGDX game is put together", s)
st += h3("Project layout", s)
st += body("The setup tool (gdx-liftoff) creates one Gradle project with several modules:", s)
st += code_block([
    "New_Games_Java/",
    "  core/       all the game: rules, AI, screens, boards  (shared)",
    "  lwjgl3/     tiny launcher for Windows/Mac/Linux",
    "  android/    tiny launcher for Android",
    "  ios/        tiny launcher for iPhone (later)",
    "  assets/     card images, fonts, sounds, level files",
], s, label_text="Folder structure")
st += h3("The game loop (the big change from Swing)", s)
st += body("In Swing, nothing happens until an event fires, then you repaint. In libGDX the framework "
           "calls your <b>render()</b> method about 60 times a second and you draw the current state "
           "every time. Your class gets these calls:", s)
st += data_table(
    ["Method", "When it runs", "What we put there"],
    [["create()", "Once at startup", "Load cards, fonts, sounds; build the first screen"],
     ["render()", "About 60 times a second", "Advance the game clock by delta time, then draw"],
     ["resize()", "Window or phone rotates", "Update the viewport"],
     ["pause()", "Phone call, app sent to background", "SAVE THE GAME. Android may kill the app after this."],
     ["resume()", "App comes back", "Reload anything the phone dropped"],
     ["dispose()", "App closes", "Free images and sounds"]],
    cols("lifecycle", [1.2 * inch, 2.4 * inch, 3.6 * inch]), s)
st += body("Each part of the game (title, table, scoreboard, planning board) is a <b>Screen</b>, and the "
           "Game class switches between them, much like swapping panels in a Swing CardLayout.", s)

# 6
st += h2("6.", "The libGDX pieces we will use most", s)
st += data_table(
    ["Tool", "What it does", "Where we use it"],
    [["Scene2D Stage + Actors", "A tree of on-screen objects that handle their own taps and drawing",
      "Cards on the table, job blocks, board rows"],
     ["Scene2D Table", "Grid-style layout, rows and columns", "Every display board; the job timeline"],
     ["Label, TextButton, ScrollPane", "Text, buttons, scrolling lists", "Truck lists, store lists, trash talk bubbles"],
     ["DragAndDrop", "Built-in drag source and drop target", "Dragging jobs into the schedule; playing a card"],
     ["Actions", "Move, fade, rotate, scale, sequence, delay", "Dealing, slamming a card, flashing an abend alert"],
     ["Skin", "One file that sets fonts and colors for all widgets", "The 1980s green screen or chalkboard look"],
     ["FreeType fonts", "Sharp text at any size", "Readable boards on small phones"],
     ["TextureAtlas", "Packs many images into one for speed", "The 54-card deck and jokers"],
     ["Preferences / Json", "Save and load data", "Grudges, stats, on-call history, level progress"],
     ["Sound / Music", "Play effects and music", "Card slap, phone ringing at 3 AM, truck horn"],
     ["AssetManager", "Loads files in the background", "Loading screens on slower phones"]],
    cols("tools", [1.7 * inch, 2.7 * inch, 2.8 * inch]), s)

# 7
st += h2("7.", "How each of our games uses it", s)
st += h3("Bid Whist with grudge-holding family characters", s)
st += bullets([
    "Rules, bidding, uptown/downtown/no trump and AI live in plain Java classes in core. No libGDX code in them.",
    "Cards are Scene2D Image actors. Actions animate the deal, the kitty pickup and a slammed winning card.",
    "Trash talk appears in speech bubbles (Label in a styled Table) near each player.",
    "Grudge memory and stats save as JSON so characters remember you next game.",
    "Proven ground: many libGDX card games exist, and the Hearts design ideas carry over."], s)
st += h3("Batch scheduler with the on-call team", s)
st += bullets([
    "The batch window is a Scene2D Table timeline; DragAndDrop places jobs on initiators.",
    "A game clock driven by render() delta time runs the night, with pause and fast forward.",
    "Abends and JCL errors pop up as alerts; paging the on-call person opens their card.",
    "Levels (jobs, dependencies, roster) live in JSON files, so new nights need no code changes."], s)
st += h3("Truck dispatch with display boards", s)
st += bullets([
    "Each board is a Screen or tab: planning, in-route, truck detail, service, store status (all and single).",
    "Boards are Tables of Labels refreshed from the simulation each tick, which suits libGDX well.",
    "The simulation (trucks, ETAs, one truck per dock, service vehicles) is plain Java, fully testable.",
    "Stores, warehouses and routes come from JSON level files as the game grows."], s)
st += ok_box("Good news: the board idea (no map) plays to libGDX's strengths. Tables and text are cheap "
             "to build and run smoothly on any phone.", s)

# 8
st += h2("8.", "Design rules to get the most out of it", s)
rules = [
    ["1. Keep game logic separate", "Rules, AI and simulations are plain Java with no libGDX imports. "
     "They are easy to test with JUnit, easy to reuse between games, and never break when the screen changes."],
    ["2. Design for touch first", "No hover, no right-click, no tiny targets. A finger is about 0.4 inch "
     "wide. If it works with a thumb it works with a mouse."],
    ["3. Design for the smallest screen", "Lay out boards for a phone held sideways, then let the PC "
     "show more columns. Use a Viewport from day one."],
    ["4. Use one simulation clock", "Batch and truck games advance by a fixed tick (for example one game "
     "minute). Pause, 2x and 4x speed come almost free."],
    ["5. Put levels in data files", "Jobs, rosters, stores, trucks and characters in JSON. New content "
     "without new code, and family members can be added as character files."],
    ["6. Save on pause()", "Phones close apps without warning. Save the game state every time pause() runs."],
    ["7. Build a shared board kit", "Both the scheduler and the dispatcher are control rooms of boards. "
     "Build the board widgets once and use them in both games."],
    ["8. Keep the art simple", "Text boards and a clean card deck look good and keep the game small. "
     "A strong theme (green screen, chalkboard) does more than detailed graphics."],
    ["9. Java 8 style in core", "Keeps the iPhone option open (see section 3)."],
]
st += data_table(["Rule", "Why"], rules, cols("rules", [2.1 * inch, 5.1 * inch]), s)

# 9
st += h2("9.", "Swing to libGDX: a translation table", s)
st += data_table(
    ["In Swing (Hearts)", "In libGDX"],
    [["JFrame", "The desktop launcher (lwjgl3 module)"],
     ["JPanel / CardLayout", "Screen, switched by the Game class"],
     ["JLabel, JButton", "Label, TextButton"],
     ["GridBagLayout / FormLayout", "Scene2D Table"],
     ["paintComponent()", "render() (runs every frame)"],
     ["ActionListener / MouseListener", "ClickListener, InputListener (also gets touches)"],
     ["javax.swing.Timer", "Actions with delay, or the delta time in render()"],
     ["ImageIcon", "Texture / TextureRegion from an atlas"],
     ["Look and Feel", "Skin"]],
    cols("swing", [3.0 * inch, 4.2 * inch]), s)

# 10
st += h2("10.", "Getting started (when you pick the first game)", s)
st += bullets([
    "Download gdx-liftoff (the setup tool). It needs JDK 17 or newer; your JDK 25 is fine.",
    "Choose platforms: Desktop and Android to start. Add iOS later.",
    "It creates a Gradle project. Eclipse opens it through Buildship (File, Import, Existing Gradle "
    "Project). IntelliJ IDEA and Android Studio also open it directly.",
    "Install Android Studio once for the Android SDK and a phone emulator, or test on your S23+.",
    "First milestone: a window showing a dealt hand of cards that you can tap on PC and phone."], s)
st += info_box("Total cost to start: $0. Google Play is $25 one time when you are ready to publish. "
               "Apple is $99 a year and needs a Mac, so that can wait.", s)

st.append(small_gap(6))
st.append(Paragraph("Sources: libgdx.com (news, 1.14.1/1.14.2 release notes, May 2026); "
                    "github.com/libgdx/gdx-liftoff (setup guide: JDK 17+, RoboVM Java 8 language level).",
                    s["footer"]))

hf = page_header_footer("Java + libGDX Guide", "New_Games_Java")
doc.build(st, onFirstPage=hf, onLaterPages=hf)
print("Wrote", os.path.abspath(OUT))
