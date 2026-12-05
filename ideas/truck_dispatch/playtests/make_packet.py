"""Build the paper playtest packet for one night (Markdown + printable PDF).

Run:  python make_packet.py
Out:  night_01_packet.md and night_01_packet.pdf in this folder.
Reads ../data/*.csv for stores, drivers, trailers and drive times.
"""
import csv
import os

from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (KeepTogether, PageBreak, Paragraph, Preformatted,
                                SimpleDocTemplate, Spacer)

HERE = os.path.dirname(os.path.abspath(__file__))
import json
NIGHT = json.load(open(os.path.join(HERE, "sim", "night_01.json"), encoding="utf-8"))
LO = NIGHT["late_order"]
DATA = os.path.join(HERE, "..", "data")
NAME = "night_01_packet"
W = 72  # screen width in characters


def read_csv(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


stores = {r["store_id"]: r for r in read_csv("stores.csv")}
times = {}
for r in read_csv("travel_times.csv"):
    times[(r["from"], r["to"])] = times[(r["to"], r["from"])] = int(r["minutes"])

ORDER = ["A103", "A107", "A109", "B101", "B105", "C102", "C106", "C110", "D104", "D108"]


def box(lines):
    """Wrap content lines in a 72-wide box; checks every line fits."""
    out = ["+" + "-" * (W - 2) + "+"]
    for ln in lines:
        if ln == "-":
            out.append("|" + "-" * (W - 2) + "|")
        elif ln == "=":
            out.append("+" + "-" * (W - 2) + "+")
        else:
            assert len(ln) <= W - 4, f"too long ({len(ln)}): {ln}"
            out.append("| " + ln.ljust(W - 4) + " |")
    out.append("+" + "-" * (W - 2) + "+")
    return "\n".join(out)


# ---------------------------------------------------------------- sections
sections = []  # (title, [paragraphs], preformatted text or None)

sections.append((
    "Night 1 paper playtest: how it works",
    [
        "You are the new Assistant Transportation Supervisor (level 1), novice difficulty, "
        "trainer Pops. It is Monday, Night 1. The pre-order period is over: you called Pine "
        "Crossing (C106) and its order is in. You did not call Mill Road (C102), so its order "
        "is missing.",
        "<b>Your job:</b> plan the whole night. For each driver, list their runs: tractor, "
        "trailer, where it loads, and the stops with pallets by zone. You don't have to work "
        "out any times; I do that.",
        "<b>Then:</b> type your plan back to me (format and examples on the last pages). I run "
        "the night by hand with the numbers in this packet plus normal ups and downs (traffic, "
        "a slow dock), and give you a shift report: who was late, dock and door waits, "
        "overtime, load mistakes, and Pops' comments.",
        "<b>Playtest numbers:</b> the rules marked (PT) are my first guesses so we can test. "
        "Mark anything that feels wrong; that is the point of the test.",
    ],
    None,
))

rules = [
    "TIME",
    "  The clock is stopped while you plan.",
    "  Drivers can start at 6:30 PM or later.",
    "  Stores open at 7:00 AM. Everything must be on the shelf by then.",
    "",
    "DRIVERS",
    "  Max 15 hours on duty from their start time, 10 of them driving.",
    "  (PT) Drive speed: FAST -10% road time, slow +10%.",
    "  (PT) Unload speed: FAST -20% unload time, slow +20%.",
    "  (PT) Gus N. is NEW: +10 min at each stop (finding the store).",
    "  Drivers stay on the clock all night (no sending them home).",
    "  Paid at least 8 hours; overtime past 8 at time-and-a-half.",
    "  (PT) Idle time over 1 hour per driver counts against you.",
    "",
    "TRAILERS",
    "  Dry van (TR01-06, TR13-14) 24 pallets. Dry goods only.",
    "  Reefer (TR07-09) 24 pallets, ONE temperature per run:",
    "    set COOL: cooler + dry goods.   set FROZEN: frozen only.",
    "  Multi-temp (TR10-12) 22 pallets, movable bulkheads:",
    "    frozen in the nose, cooler in the middle, dry at the rear.",
    "  Tractors T01-T08 (T08 is the spare).",
    "  Any tractor pulls any trailer.",
    "",
    "LOADING",
    "  GW grocery = dry goods, 4 doors.",
    "  PW perishables = cooler and frozen, 3 doors.",
    "  (PT) A door loads one trailer at a time, 30 min each.",
    "       Doors start loading at 6:30 PM. The warehouse preloads",
    "       the next trailer while trucks are out. Hooking up a",
    "       trailer that is already loaded takes 10 min.",
    "  (PT) Multi-temp with dry AND cold: load cold at PW (30 min),",
    "       drive to GW (10 min), top off the dry (15 min).",
    "  You don't need to say PW or GW: the game works out where",
    "  each load comes from. Door numbers are optional too.",
    "  The warehouse times the loading to your leave time.",
    "  Loaded in reverse stop order automatically (level 1).",
    "",
    "STORES",
    "  One dock each: one truck at a time. A second truck waits.",
    "  Drivers unload their own trucks (live unload).",
    "  Unload min (store table) is for a full trailer.",
    "  (PT) 12 pallets or fewer at a stop = half the unload time.",
    "  Deliver inside each store's window.",
    "  D104 is days only (6 AM-2 PM).",
    "  C110 has no crew before 10 PM (window 10 PM-6 AM).",
    "  Night crews start at 10 PM. Before 10 PM a store can take",
    "  up to its Recv pallets. After 10 PM it can take more",
    "  (the unload is a little slower).",
    "  (PT) Perishables: cooler/frozen landing BEFORE MIDNIGHT is",
    "       fine only up to the store's cooler/freezer room (1-2",
    "       pallets). More than that early = 'warm dock' mark.",
    "       Best: cold lands midnight to 6 AM. (PT) 15-minute grace",
    "       before midnight; earlier counts more the earlier it is.",
    "",
    "RUNS AND SPLITS",
    "  A run can have any number of stops (separate with / ).",
    "  Trailer space is shared by all stops on the run.",
    "  Any order can be split across trucks, by zone or by count.",
    "  Each piece is its own delivery: dock time + its own unload.",
    "  Loads/nite is what a store usually gets, not a cap.",
    "",
    "MILL ROAD (C102): NO ORDER YET",
    "  Pick one and write it in your plan:",
    "   CALL      - order comes in at 7:30 PM: DRY {} COOL {} FRZ {}".format(*LO["CALL"]),
    "   LAST WEEK - send last week's order:  DRY {} COOL {} FRZ {}".format(*LO["LAST WEEK"]),
    "   MINIMUM   - send the store minimum:  DRY {}  COOL {} FRZ {}".format(*LO["MINIMUM"]),
    "  Late orders are PICKED LAST: (PT) C102's freight is ready",
    "  to load at 11:00 PM, whichever you pick. If you called and",
    "  it still ends up late, that's the store's fault, not yours.",
]
sections.append(("Rules for tonight", [], box(["RULES FOR NIGHT 1"] + ["="] + rules)))

memo = """   .--------------------------------------------------------------.
   |  MEMO                                  From: Frank "Pops" C. |
   |--------------------------------------------------------------|
   |  Kid,                                                        |
   |                                                              |
   |  Pine Crossing (C106) forgets to cradle their order unit     |
   |  more than they remember. Might be worth a call.             |
   |                                                              |
   |  Mill Road (C102), their dock crew moves like molasses.      |
   |  Give 'em an extra half hour.                                |
   |                                                              |
   |  Oak Hill (D104) is days only. Don't you send a truck there  |
   |  before 6 AM, the neighbors will have my hide.               |
   |                                                              |
   |  Lonnie called in. Hank's covering for him tonight.          |
   |                                                              |
   |  I'll be at my desk if you need me.          - Pops          |
   '--------------------------------------------------------------'"""
sections.append(("Pops' memo", [], memo))

NOTES = {"A107": "PRODUCE", "A109": "LONG", "C110": "10P+", "D104": "DAYS"}
orders = {sid: tuple(v) + (NOTES.get(sid, ""),) for sid, v in NIGHT["orders"].items()}
orders["C102"] = None
SECT = {"A": "NE (N to E)", "B": "SE (E to S)", "C": "SW (S to W)", "D": "NW (W to N)"}
ol = ["TONIGHT'S ORDERS       Monday, Night 1          6:05 PM    Week 1", "=",
      f"{'Store':<19} {'Dist':>4} {'Window':<7}  {'DRY':>4} {'COOL':>4} {'FRZ':>3} {'TOTAL':>5} {'Recv':>4} Notes", "-"]
tot = [0, 0, 0]
last = None
for sid in ORDER:
    s = stores[sid]
    if s["sector"] != last:
        if last:
            ol.append("-")
        ol.append(f"SECTOR {s['sector']}  {SECT[s['sector']]}")
        last = s["sector"]
    name = s["name"].replace("Valley Junction", "Valley Jct")
    win = s["delivery_window"].replace("PM", "P").replace("AM", "A")
    star = "*" if s["special_hours"] else " "
    head = f"{sid} {name:<14} {times[('GW', sid)]:>3}m {win:<7}{star}"
    o = orders[sid]
    if o is None:
        ol.append(f"{head}  -- NO ORDER YET --      [CALL]")
    else:
        d, c, f_, note = o
        tot[0] += d; tot[1] += c; tot[2] += f_
        ol.append(f"{head} {d:>4} {c:>4} {f_:>3} {d + c + f_:>5} {s['receiving_capacity_pallets']:>4} {note}")
ol += ["-", f"{'TOTAL (9 of 10 stores in)':<33} {tot[0]:>4} {tot[1]:>4} {tot[2]:>3} {sum(tot):>5} pallets",
       "Plus C102 Mill Road (see rules). About 24 trailer loads tonight."]
sections.append(("Screen 2: Tonight's orders", [
    "Pallets by zone. Dist = drive time from the grocery warehouse (GW). "
    "Recv = how many pallets the store can take before its night crew starts at 10 PM. "
    "* = special-hours store."], box(ol)))

sl = ["STORE DETAILS", "=",
      f"{'Store':<19} {'Window':<8} {'Unload':>6} {'Cool':>4} {'Frz':>4} {'Recv':>4} {'Loads':>5} Notes",
      f"{'':<19} {'':<8} {'(full)':>6} {'room':>4} {'room':>4} {'':>4} {'/nite':>5}", "-"]
for sid in ORDER:
    s = stores[sid]
    name = s["name"].replace("Valley Junction", "Valley Jct")
    note = {"C102": "slow crew", "D104": "days only", "A109": "long run",
            "C110": "opens 10P"}.get(sid, "")
    sl.append(f"{sid} {name:<14} {s['delivery_window']:<8} {s['unload_minutes_live']:>5}m"
              f" {s['cooler_pallets']:>4} {s['freezer_pallets']:>4} {s['receiving_capacity_pallets']:>4}"
              f" {s['loads_per_night']:>5} {note}")
sl += ["-", "Cooler/freezer room = cold pallets the store can hold if they arrive",
       "early (before midnight) with the dry load."]
sections.append(("Store details", [], box(sl)))

fleet = """+----------------------------------------------------------------------+
|  FLEET BOARD            Monday, Night 1          6:10 PM    Week 1   |
+----------------------------------------------------------------------+
| DRIVERS                                                              |
| Nbr  Name             Drive  Unload Reliab  Equip   Routes   Hrs left|
|----------------------------------------------------------------------|
| D11  Earl H.          slow   avg    solid   excel   north    15:00   |
| D12  Ray D.           FAST   FAST   avg     HARD    avg      15:00   |
| D13  Vernon P.        avg    slow   solid   good    all      15:00   |
| D14  Lonnie B.        -- CALLED IN --                                |
| D15  Gus N.           avg    FAST   solid   good    NEW      15:00   |
| D16  Dottie S.        FAST   FAST   solid   excel   south    15:00   |
| D17  Walt B.          slow   slow   solid   good    all      15:00   |
| D18  Hank R.          avg    avg    avg     avg     avg      15:00   |
|----------------------------------------------------------------------|
| TRACTORS                          | TRAILERS                         |
| T01 ready   T05 ready             | TR01-06,13-14 dry 24p  8 ready   |
| T02 ready   T06 ready             | TR07-09 reefer   24p   3 ready   |
| T03 ready   T07 ready             | TR10-12 multi    22p   3 ready   |
| T04 ready   T08 SPARE             |   (bulkheads set at the dock)    |
+----------------------------------------------------------------------+"""
sections.append(("Screen 3: Fleet board", [
    "7 drivers tonight (Lonnie called in, Hank covering). Ray is hard on equipment; "
    "Earl knows the north routes, Dottie the south. (PT) Route knowledge has no time effect "
    "tonight except Gus (NEW)."], fleet))

with open(os.path.join(HERE, "..", "screens", "04_map.md"), encoding="utf-8") as f:
    mp = f.read()
start = mp.index("```", mp.index("## 4a")) + 3
whole_map = mp[start:mp.index("```", start)].strip("\r\n")
whole_map = "\n".join(l.rstrip("\r") for l in whole_map.splitlines()[:-3])  # drop button row
whole_map += "\n+----------------------------------------------------------------------+"
sections.append(("Screen 4: Map", [
    "Drive times shown are from the grocery warehouse (GW). The fleet center (FC) is next "
    "to GW; tractors start the night at GW."], whole_map))

cols = ["GW", "PW"] + ORDER
mx = ["DRIVE TIMES (minutes, average)", "=",
      "      " + "".join(f"{c:>5}" for c in cols), "-"]
for r in cols:
    row = f"{r:<6}"
    for c in cols:
        row += f"{'--' if r == c else times[(r, c)]:>5}"
    mx.append(row)
mx += ["-", "Read across: GW to A109 = 75 min. Same both ways."]
sections.append(("Drive times between every stop", [
    "Every pair, both warehouses and all 10 stores. Grouped by sector so neighbors sit "
    "next to each other."], box(mx)))

sheet = ["ORDER TALLY: tick off pallets as you assign them", "=",
         "Store          DRY   COOL  FRZ    Assigned to (driver/run)", "-"]
for sid in ORDER:
    o = orders[sid]
    if o is None:
        sheet.append(f"{sid} Mill Rd     ___   ___   ___    ____________________________")
    else:
        sheet.append(f"{sid} {stores[sid]['name'][:10]:<10} {o[0]:>4}  {o[1]:>4} {o[2]:>4}    ____________________________")
    sheet.append("")
sections.append(("Order tally (worksheet)", [], box(sheet)))

def driver_block(n):
    out = [f"DRIVER {n}:  Nbr/name ______________   Start time ________", ""]
    for run in (1, 2, 3):
        out += [f" RUN {run}  Tractor ____  Trailer ____  Reefer temp (COOL/FROZEN) ____",
                "        Load at  PW / GW / both    Door(s) ____",
                "        Stop 1 ______  DRY ___ COOL ___ FRZ ___",
                "        Stop 2 ______  DRY ___ COOL ___ FRZ ___", ""]
    return out


for pair in ((1, 2), (3, 4), (5, 6), (7,)):
    lines = []
    for n in pair:
        lines += driver_block(n) + ["-"]
    if pair == (7,):
        lines += ["C102 Mill Road:  CALL / LAST WEEK / MINIMUM   (circle one)", "",
                  "Notes:", "", "", "", ""]
    else:
        lines = lines[:-1]
    sections.append((f"Planning worksheet: driver{'s' if len(pair) > 1 else ''} {'-'.join(map(str, pair))}",
                     ["One block per driver. Use the back for notes."] if pair == (1, 2) else [],
                     box(lines)))

example = [
    "HOW TO TYPE YOUR PLAN BACK TO ME", "=",
    "One line per run: tractor, trailer, where it loads, then the stops",
    "in order with pallets (D = dry, C = cool, F = frozen).",
    "Start each driver with a line: number, name, start time.",
    "",
    "  D16 Dottie start 7:00P",
    "    R1 T01 TR10 multi  PW      A107 F6 C16",
    "    R2 T01 TR01 dry    GW      B101 D24",
    "",
    "  D12 Ray start 9:00P",
    "    R1 T02 TR02 dry    GW      A103 D22 / A107 D2",
    "    R2 T02 TR07 reefer COOL PW+GW  B105 C10 D10",
    "",
    "  C102: CALL",
    "-",
    "Shortcuts that are fine:",
    "  - Leave out doors; I use the first free one.",
    "  - Two stops on one run: separate with  /  (first stop first).",
    "  - Reefer runs: COOL or FROZEN is optional; the game sets it",
    "    from the freight if you leave it out.",
    "  - Hold a loaded truck until a set time: LEAVE 11:45P",
    "  - Or say when it should get to the first stop: ARRIVE 12:15A",
    "  - Any notes in plain words: 'hold Earl for D104 in the morning'.",
    "-",
    "These lines are just to show the format. Plan your own night.",
]
sections.append(("How to enter your plan", [
    "Typing it back in this short form is all I need. Rough is fine; I'll ask if something "
    "isn't clear."], box(example)))


# ---------------------------------------------------------------- outputs
def write_md():
    out = ["# Truck dispatch: Night 1 paper playtest", "",
           "Generated by make_packet.py from data/*.csv. Printable copy: night_01_packet.pdf.", ""]
    for title, paras, pre in sections:
        out += [f"## {title}", ""]
        for p in paras:
            out += [p.replace("<b>", "**").replace("</b>", "**"), ""]
        if pre:
            out += ["```", pre, "```", ""]
    with open(os.path.join(HERE, NAME + ".md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out))


def write_pdf():
    body = ParagraphStyle("body", fontName="Helvetica", fontSize=10, leading=14,
                          alignment=TA_LEFT, wordWrap="CJK", spaceAfter=6)
    h = ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=13, leading=17, spaceAfter=6)
    title = ParagraphStyle("t", fontName="Helvetica-Bold", fontSize=17, leading=22, spaceAfter=10)
    mono = ParagraphStyle("m", fontName="Courier", fontSize=8.6, leading=10.4)
    # Courier is 0.6 em wide: 72 chars * 8.6 * 0.6 = 371.5 pt = 5.2 in, fits 7 in usable width
    usable = letter[0] - 1.5 * inch
    for _, _, pre in sections:
        if pre:
            longest = max(len(l) for l in pre.splitlines())
            assert longest * 8.6 * 0.6 <= usable, f"block too wide: {longest} chars"

    def footer(c, d):
        c.saveState()
        c.setFont("Helvetica", 8)
        c.drawString(0.75 * inch, 0.5 * inch, "Truck dispatch - Night 1 paper playtest")
        c.drawRightString(letter[0] - 0.75 * inch, 0.5 * inch, f"Page {d.page}")
        c.restoreState()

    doc = SimpleDocTemplate(os.path.join(HERE, NAME + ".pdf"), pagesize=letter,
                            leftMargin=0.75 * inch, rightMargin=0.75 * inch,
                            topMargin=0.7 * inch, bottomMargin=0.8 * inch,
                            title="Truck dispatch - Night 1 paper playtest")
    story = [Paragraph("Truck dispatch: Night 1 paper playtest", title)]
    for i, (t, paras, pre) in enumerate(sections):
        if i > 0:
            story.append(PageBreak())
        story.append(Paragraph(t, h))
        for p in paras:
            story.append(Paragraph(p, body))
        if pre:
            story.append(Spacer(1, 4))
            lines = pre.splitlines()
            # split long blocks (worksheet) into page-size chunks at box-friendly points
            chunk = 62
            for k in range(0, len(lines), chunk):
                story.append(Preformatted("\n".join(lines[k:k + chunk]), mono))
    doc.build(story, onFirstPage=footer, onLaterPages=footer)


write_md()
write_pdf()
print("ok")
