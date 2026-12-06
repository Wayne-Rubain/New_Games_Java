"""Truck dispatch: run one night from a typed plan (paper-playtest helper).

Usage:
    python sim_night.py inputs/test_01_novice.txt            (seed 1: same result every run)
    python sim_night.py inputs/test_01_novice.txt --seed 7   (different traffic / dock luck)
    python sim_night.py inputs/test_01_novice.txt --flat     (no ups and downs, pure averages)

Writes results/<input name>_report.txt and prints it.
Plan format: see playtests/night_01_packet.md, "How to enter your plan".
This is a throwaway prototype for testing the rules, not the real game.
"""
import argparse
import csv
import heapq
import json
import os
import random
import re
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data")
W = 72


# ------------------------------------------------------------------ time helpers
def parse_time(s):
    """'7:00P', '11P', '12:15A', '6:30PM' -> minutes from Monday midnight (night runs past 1440)."""
    m = re.fullmatch(r"(\d{1,2})(?::(\d{2}))?\s*([AP])M?", s.strip().upper())
    if not m:
        raise ValueError(f"can't read time '{s}'")
    h, mi, ap = int(m.group(1)), int(m.group(2) or 0), m.group(3)
    h = h % 12 + (12 if ap == "P" else 0)
    t = h * 60 + mi
    if ap == "A":
        t += 1440  # morning = next day
    return t


def fmt(t):
    t = int(round(t))
    h, m = divmod(t % 1440, 60)
    ap = "A" if h < 12 else "P"
    h12 = h % 12 or 12
    return f"{h12}:{m:02d}{ap}"


def dur(m):
    m = int(round(m))
    return f"{m // 60}:{m % 60:02d}"


def window(s):
    a, b = s.split("-")
    o, c = parse_time(a.replace("PM", "P").replace("AM", "A")), parse_time(b.replace("PM", "P").replace("AM", "A"))
    if o >= 1440 and c >= 1440 and c > o:  # day window like 6AM-2PM
        return o, c
    if c < o:
        c += 1440
    return o, c


# ------------------------------------------------------------------ data
def read_csv(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


STORES = {r["store_id"]: r for r in read_csv("stores.csv")}
DRIVERS = {r["driver_nbr"]: r for r in read_csv("drivers.csv")}
UNITS = {r["unit_id"]: r for r in read_csv("trucks.csv")}
BASE_UNITS = dict(UNITS)
TT = {}
for r in read_csv("travel_times.csv"):
    TT[(r["from"], r["to"])] = TT[(r["to"], r["from"])] = int(r["minutes"])
for k in ("GW", "PW"):
    TT[(k, k)] = 0
DOORS = {r["warehouse_id"]: int(r["loading_doors"]) for r in read_csv("warehouses.csv")}


def speed_word(v):
    v = v.lower()
    return "fast" if "fast" in v else "slow" if "slow" in v else "average"


# ------------------------------------------------------------------ plan parsing
def parse_plan(path, issues):
    drivers, order, c102 = {}, [], None
    cur = None
    with open(path, encoding="utf-8") as f:
        lines = f.readlines()
    for n, raw in enumerate(lines, 1):
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        up = line.upper()
        m = re.match(r"^C102\s*:\s*(CALL|LAST\s*WEEK|MINIMUM)\s*$", up)
        if m:
            c102 = re.sub(r"\s+", " ", m.group(1))
            continue
        m = re.match(r"^(D\d\d)\b(.*)$", up)
        if m and not re.match(r"^D\d\d\d", up):
            nbr, rest = m.group(1), m.group(2)
            st = re.search(r"START\s+(\S+)", rest)
            start = None
            if st:
                try:
                    start = parse_time(st.group(1))
                except ValueError:
                    issues.append(("PLAN", f"line {n}: can't read start time '{st.group(1)}'"))
            cur = {"nbr": nbr, "start": start, "runs": [], "line": n}
            if nbr in drivers:
                issues.append(("PLAN", f"line {n}: driver {nbr} listed twice; runs added to the first listing"))
                cur = drivers[nbr]
            else:
                drivers[nbr] = cur
                order.append(nbr)
            continue
        m = re.match(r"^R(\d+)\s+(.*)$", up)
        if m:
            if cur is None:
                issues.append(("PLAN", f"line {n}: run with no driver above it; skipped"))
                continue
            run = parse_run(m.group(2), n, issues)
            if run:
                run["label"] = f"R{m.group(1)}"
                cur["runs"].append(run)
            continue
        issues.append(("PLAN", f"line {n}: couldn't read this line: '{line}'"))
    return drivers, order, c102


def parse_run(text, n, issues):
    run = {"tractor": None, "trailer": None, "temp": None, "load": None, "typeword": None,
           "leave": None, "arrive": None, "bobtail": False, "stops": [], "line": n}
    head, _, tail = text.partition("/")
    toks = head.split()
    stop_toks, i = [], 0
    while i < len(toks):
        t = toks[i]
        if re.fullmatch(r"[ABCD]\d{3}", t):
            stop_toks = toks[i:]
            break
        if t in ("LEAVE", "ARRIVE") and i + 1 < len(toks):
            try:
                run[t.lower()] = parse_time(toks[i + 1])
            except ValueError:
                issues.append(("PLAN", f"line {n}: can't read {t.lower()} time '{toks[i + 1]}'"))
            i += 2
            continue
        if re.fullmatch(r"T\d\d", t):
            run["tractor"] = t
        elif re.fullmatch(r"TR\d\d", t):
            run["trailer"] = t
        elif t in ("COOL", "FROZEN"):
            run["temp"] = t
        elif t in ("PW", "GW", "PW+GW", "GW+PW"):
            run["load"] = t
        elif t in ("DRY", "REEFER", "MULTI", "MULTI-TEMP", "VAN"):
            run["typeword"] = t
        elif t == "BOBTAIL":
            run["bobtail"] = True
        else:
            issues.append(("PLAN", f"line {n}: didn't understand '{t}'"))
        i += 1
    chunks = [" ".join(stop_toks)] + ([s for s in tail.split("/")] if tail else [])
    for ch in chunks:
        p = ch.split()
        if not p:
            continue
        if not re.fullmatch(r"[ABCD]\d{3}", p[0]):
            issues.append(("PLAN", f"line {n}: stop '{ch.strip()}' doesn't start with a store number"))
            continue
        stop = {"store": p[0], "D": 0, "C": 0, "F": 0, "drop": False}
        for q in p[1:]:
            mm = re.fullmatch(r"([DCF])(\d{1,2})", q)
            if q == "DROP":
                stop["drop"] = True
            elif mm:
                stop[mm.group(1)] += int(mm.group(2))
            else:
                issues.append(("PLAN", f"line {n}: didn't understand '{q}' at {p[0]}"))
        run["stops"].append(stop)
    if not run["stops"]:
        issues.append(("PLAN", f"line {n}: run has no stops; skipped"))
        return None
    for st_ in run["stops"][:-1]:
        if st_["drop"]:
            issues.append(("PLAN", f"line {n}: DROP at {st_['store']} isn't the last stop; the "
                                   "trailer stays at the store, so only the last stop can be a drop. "
                                   "Treated as a live unload"))
            st_["drop"] = False
    if run["bobtail"]:
        run["stops"] = run["stops"][:1]
    return run


# ------------------------------------------------------------------ resources
class Slots:
    """Busy intervals for one door or dock. Finds the earliest gap."""

    def __init__(self):
        self.busy = []  # (start, end, who)

    def earliest(self, t, length):
        s = t
        for a, b, _ in sorted(self.busy):
            if s + length <= a:
                break
            if b > s:
                s = max(s, b)
        return s

    def book(self, s, length, who):
        self.busy.append((s, s + length, who))


# ------------------------------------------------------------------ simulation
def simulate(plan_path, seed, flat, night_file="night_01.json"):
    night = json.load(open(os.path.join(HERE, night_file), encoding="utf-8"))
    UNITS.clear()
    UNITS.update(BASE_UNITS)
    for uid, typ, cap in night.get("extra_trailers", []):
        UNITS[uid] = {"unit_id": uid, "type": typ, "capacity_pallets": str(cap),
                      "refrigerated": "no" if typ == "dry van" else "yes", "notes": "extra"}
    R = night["rules"]
    rnd = random.Random(seed)
    issues = []   # (kind, text) before the night
    events = []   # (time, text)
    flags = defaultdict(list)  # scorecard category -> texts
    drivers, dorder, c102 = parse_plan(plan_path, issues)

    # ---- orders (C102 decision)
    orders = {k: list(v) for k, v in night["orders"].items()}
    lo = night["late_order"]
    c102_ready = None
    if c102:
        orders[lo["store"]] = list(lo[c102])
        c102_ready = parse_time(lo["freight_ready"])
        if c102 == "CALL":
            events.append((parse_time(lo["call_arrives"]), f"C102 Mill Road's order comes in (you called): "
                                       f"D{lo['CALL'][0]} C{lo['CALL'][1]} F{lo['CALL'][2]}"))
        events.append((c102_ready, f"C102's freight is picked (late orders are picked last); "
                                   f"ready to load"))
    else:
        issues.append(("C102", "No C102 decision (CALL / LAST WEEK / MINIMUM). The store never got "
                               "a call. Anything sent there is a guess."))

    doors_open = parse_time(R["doors_open"])
    earliest = parse_time(R["earliest_driver_start"])
    crew = parse_time(R["crew_start"])
    cold_ok = parse_time(R["cold_ok_after"])
    opens = parse_time(R["stores_open"])

    # ---- plan checks before the night
    for nbr in dorder:
        d = drivers[nbr]
        if nbr not in DRIVERS:
            issues.append(("PLAN", f"{nbr}: no such driver"))
            continue
        name = DRIVERS[nbr]["name"]
        d["name"] = name
        if nbr in night["called_in"]:
            if d["runs"]:
                issues.append(("DRIVER", f"{nbr} {name} called in tonight but has runs in the plan; "
                                         "their runs did not go out"))
            else:
                issues.append(("INFO", f"{nbr} {name} called in tonight (not paid); start time kept for the week"))
            d["runs"] = []
        diff = DRIVERS[nbr]["difficulty"]
        if diff != "all" and night["difficulty"] not in diff:
            issues.append(("DRIVER", f"{nbr} {name} isn't on the roster at {night['difficulty']}; "
                                     "their runs did not go out"))
            d["runs"] = []
        if d["start"] is None:
            d["start"] = earliest
            issues.append(("PLAN", f"{nbr} {name}: no start time; used {fmt(earliest)}"))
        elif d["start"] < earliest:
            issues.append(("PLAN", f"{nbr} {name}: start {fmt(d['start'])} is before "
                                   f"{fmt(earliest)}; used {fmt(earliest)}"))
            d["start"] = earliest
    # Wayne 12/4: start times are the week's union schedule. All drivers start inside a set
    # 2-hour window (staggered), except one driver who may always start late (the day store).
    starts = sorted((drivers[n_]["start"], n_) for n_ in dorder
                    if "name" in drivers[n_] and drivers[n_]["runs"])
    win = R["start_window_minutes"]
    best_cover, best_i = 0, 0
    for i, (st0, _) in enumerate(starts):
        cnt = sum(1 for s_, _ in starts if st0 <= s_ <= st0 + win)
        if cnt > best_cover:
            best_cover, best_i = cnt, i
    outside = [n_ for s_, n_ in starts if not (starts[best_i][0] <= s_ <= starts[best_i][0] + win)] if starts else []
    if len(outside) > R["late_start_drivers_allowed"]:
        issues.append(("SCHEDULE", f"Start times: {len(outside)} drivers start outside the 2-hour window "
                                   f"({fmt(starts[best_i][0])}-{fmt(starts[best_i][0] + win)}): "
                                   f"{', '.join(outside)}. Only {R['late_start_drivers_allowed']} late starter is "
                                   "allowed (the day store); the week's schedule is set"))
        flags["Schedule rule"].append(f"{len(outside)} drivers outside the start window")
    elif outside:
        issues.append(("INFO", f"Late starter this week: {', '.join(outside)} (allowed: one, for the day store)"))

    unused = [n for n in DRIVERS if n not in drivers and n not in night["called_in"]
              and ("all" in DRIVERS[n]["difficulty"] or night["difficulty"] in DRIVERS[n]["difficulty"])]
    for n in unused:
        issues.append(("INFO", f"{n} {DRIVERS[n]['name']} has no runs tonight; still paid 8 hours "
                               "(roster is fixed, every driver is guaranteed 8)"))

    for nbr in dorder:
        for run in drivers[nbr]["runs"]:
            check_run(nbr, run, issues, flags)

    # ---- state
    tractor_free = defaultdict(lambda: (0, None))   # unit -> (free time, driver)
    trailer_free = {}
    trailer_where = {}
    for u, r in UNITS.items():
        if r["type"] != "tractor":
            trailer_free[u] = (0, None)
            trailer_where[u] = night["trailer_start"][r["type"]]
    doors = {wh: [Slots() for _ in range(n)] for wh, n in DOORS.items()}
    docks = defaultdict(Slots)
    delivered = defaultdict(lambda: [0, 0, 0])
    rejected = defaultdict(lambda: [0, 0, 0])
    refused = defaultdict(lambda: [0, 0, 0])     # extra freight the store wouldn't take
    extra_kept = defaultdict(lambda: [0, 0, 0])
    before_crew = defaultdict(int)
    cold_early = defaultdict(lambda: [0, 0])
    warm = defaultdict(list)   # store -> (pallets over room, minutes before midnight, pallet-hours, who)
    trace = defaultdict(list)   # driver -> (start, end, char)
    door_trace = defaultdict(list)
    dock_trace = defaultdict(list)
    departures = []   # (time, driver, run, stores)
    dstate = {}
    run_spans = defaultdict(list)   # driver -> (start of work, back, run label)
    dropped = defaultdict(list)      # store -> [{tr, empty_at, at_dock, by, got}]
    bobtail_min = []                 # (driver run, minutes driven with no trailer)
    INF = 10 ** 9
    for nbr in dorder:
        d = drivers[nbr]
        if "name" not in d or nbr in night["called_in"]:
            continue
        sp = DRIVERS[nbr]
        dstate[nbr] = {"t": d["start"], "where": "GW", "drive": 0, "first": None, "last": d["start"],
                       "dfac": R["drive_factor"][speed_word(sp["driving_speed"])],
                       "ufac": R["unload_factor"][speed_word(sp["unload_speed"])],
                       "new": "new" in sp["route_knowledge"].lower(), "i": 0}
        events.append((d["start"], f"{nbr} {d['name']} signs in"))

    def vary(lo_, hi_):
        return 1.0 if flat else rnd.uniform(lo_, hi_)

    def drive(nbr, a, b, t):
        st = dstate[nbr]
        m = TT[(a, b)] * st["dfac"] * vary(0.95, 1.2)
        st["drive"] += m
        trace[nbr].append((t, t + m, "-"))
        return t + m

    def wait(nbr, t0, t1):
        if t1 > t0:
            trace[nbr].append((t0, t1, "w"))

    def crew_unload(S, pallets):
        um = float(S["unload_minutes_live"])
        return um / 2 if pallets <= R["half_unload_max_pallets"] else um

    def do_drop(nbr, run, s, sid, S, tag, who, t, o, c):
        """Leave the loaded trailer at the store. It holds the dock until the store's night crew
        (from 10 PM) empties it. If an empty dropped trailer is there, take it home (swap)."""
        pallets = s["Dg"] + s["Cg"] + s["Fg"]
        cu = crew_unload(S, pallets)
        took = next((x for x in dropped[sid] if not x["got"]), None)
        extra = R["swap_extra_minutes"] if took else 0
        ds = t
        for _ in range(4):  # the booking length depends on the start time
            dd = ds + R["drop_minutes"] + extra
            empty_at = max(dd, crew) + cu
            ds2 = docks[sid].earliest(t, empty_at - ds)
            if ds2 == ds:
                break
            ds = ds2
        took = next((x for x in dropped[sid] if not x["got"]), None)
        if took and took["empty_at"] > ds:
            # the trailer there isn't empty yet: wait for it, so the swap can happen
            ds = max(ds, took["empty_at"])
        extra = R["swap_extra_minutes"] if took else 0
        dd = ds + R["drop_minutes"] + extra
        empty_at = max(dd, crew) + cu
        if ds > t:
            msg = f"{tag} waited {dur(ds - t)} at {sid}'s dock (dropped trailer / truck ahead)"
            flags["Dock waits"].append(msg)
            events.append((t, msg))
            wait(nbr, t, ds)
            dock_trace[sid].append((t, ds, "w"))
        docks[sid].book(ds, empty_at - ds, tag + " drop")
        dock_trace[sid].append((dd, empty_at, "U"))
        trace[nbr].append((ds, dd, "#"))
        if took:
            took["got"] = True
            events.append((ds, f"{tag} swaps at {sid}: drops {run['trailer']}, takes the empty {took['tr']}"))
        else:
            events.append((ds, f"{tag} drops {run['trailer']} at {sid} ({pallets} pallets); store crew "
                               f"unloads it, empty about {fmt(empty_at)}"))
        dropped[sid].append({"tr": run["trailer"], "empty_at": empty_at, "at_dock": True,
                             "by": tag, "got": False})
        trailer_free[run["trailer"]] = (INF, who)
        trailer_where[run["trailer"]] = sid
        if ds > c:
            flags["Late deliveries"].append(f"{sid}: {tag} dropped at {fmt(ds)}, after the window closed ({fmt(c)})")
        elif c <= opens + 60 and empty_at > opens:
            flags["Late deliveries"].append(f"{sid}: dropped trailer not unloaded until {fmt(empty_at)}, "
                                            "after the store opened (7:00A)")
        # cold rides in the running reefer until the crew unloads it
        cs = empty_at - cu
        cold_line = cold_ok - R["cold_grace_minutes"]
        if cs < cold_line and s["Cg"] + s["Fg"]:
            S_c, S_f = int(S["cooler_pallets"]), int(S["freezer_pallets"])
            bc, bf = cold_early[sid]
            cold_early[sid][0] += s["Cg"]
            cold_early[sid][1] += s["Fg"]
            over = (max(0, bc + s["Cg"] - S_c) - max(0, bc - S_c)) + (max(0, bf + s["Fg"] - S_f) - max(0, bf - S_f))
            if over:
                warm[sid].append((over, cold_ok - cs, over * (cold_ok - cs) / 60, tag))
        for z, key in enumerate(("Dg", "Cg", "Fg")):
            delivered[sid][z] += s[key]
        for z, key in enumerate(("Dx", "Cx", "Fx")):
            rejected[sid][z] += s.get(key, 0)
        return dd, (took["tr"] if took else None)

    def bobtail_run(nbr, d, run, tag, who, t):
        """Tractor alone goes out, hooks a dropped empty, brings it back."""
        st = dstate[nbr]
        sid = run["stops"][0]["store"]
        tf, tw = tractor_free[run["tractor"]]
        if tf > t and tw and tw != who:
            flags["Double booking"].append(f"{run['tractor']} was still out with {tw} until {fmt(tf)}; "
                                           f"{tag} was ready at {fmt(t)} and waited {dur(tf - t)} for it")
            wait(nbr, t, tf)
            t = tf
        if run.get("leave") and t < run["leave"]:
            trace[nbr].append((t, run["leave"], "h"))
            t = run["leave"]
        t0 = t
        t = drive(nbr, st["where"], sid, t)
        bobtail_min.append((tag, t - t0))
        took = next((x for x in dropped[sid] if not x["got"]), None)
        if not took:
            msg = f"{tag}: bobtailed to {sid} but there was no dropped trailer to bring back"
            flags["Bobtail runs"].append(msg)
            events.append((t, msg))
            tr_ = None
        else:
            if took["empty_at"] > t:
                msg = f"{tag} waited {dur(took['empty_at'] - t)} at {sid} for {took['tr']} to be emptied"
                flags["Dock waits"].append(msg)
                events.append((t, msg))
                wait(nbr, t, took["empty_at"])
                t = took["empty_at"]
            trace[nbr].append((t, t + R["hook_minutes"], "#"))
            t += R["hook_minutes"]
            took["got"] = True
            tr_ = took["tr"]
            events.append((t, f"{tag} hooks the empty {tr_} at {sid} (bobtail run)"))
        nxt = next((r for r in d["runs"][st["i"]:] if not r.get("skip")), None)
        home = nxt["wh"][0] if nxt else "GW"
        t = drive(nbr, sid, home, t)
        st["where"] = home
        if tr_:
            trailer_free[tr_] = (t, who)
            trailer_where[tr_] = home
        tractor_free[run["tractor"]] = (t, who)
        events.append((t, f"{tag} back at {home}" + (f" with {tr_}" if tr_ else "")))
        run_spans[nbr].append((t0, t, run["label"]))
        st["t"] = st["last"] = t
        if st["first"] is None:
            st["first"] = t0
        return t

    heap = [(dstate[n]["t"], i, n) for i, n in enumerate(dstate)]
    heapq.heapify(heap)
    while heap:
        _, _, nbr = heapq.heappop(heap)
        st, d = dstate[nbr], drivers[nbr]
        if st["i"] >= len(d["runs"]):
            continue
        run = d["runs"][st["i"]]
        st["i"] += 1
        if run.get("skip"):
            heapq.heappush(heap, (st["t"], st["i"], nbr))
            continue
        who = f"{nbr} {d['name']}"
        trace_mark = len(trace[nbr])
        tag = f"{who} {run['label']}"
        t = st["t"]
        wh_first = run["wh"][0]
        if st["where"] != wh_first:
            t = drive(nbr, st["where"], wh_first, t)
            st["where"] = wh_first
        if run.get("arrive") and not run.get("leave"):
            first = run["stops"][0]["store"]
            avg = TT[(run["wh"][-1], first)] * st["dfac"]
            run["leave"] = run["arrive"] - avg
            events.append((t, f"{tag}: to arrive {first} by {fmt(run['arrive'])}, plan to leave "
                              f"{fmt(run['leave'])}"))
        # when this run really needs its tractor and trailer: now, or in time for a planned LEAVE
        lead = R["load_minutes"] + R["hook_minutes"] + \
            (R["topoff_minutes"] + TT[("PW", "GW")] if len(run["wh"]) == 2 else 0)
        need = max(t, run["leave"] - lead) if run.get("leave") else t
        # tractor
        tf, tw = tractor_free[run["tractor"]]
        if tf > need and tw and tw != who:
            flags["Double booking"].append(f"{run['tractor']} was still out with {tw} until {fmt(tf)}; "
                                           f"{tag} was ready at {fmt(need)} and waited {dur(tf - need)} for it")
            events.append((t, f"{tag}: tractor {run['tractor']} is still out with {tw}; waiting"))
            wait(nbr, t, tf)
            t = tf
        if run.get("bobtail"):
            t = bobtail_run(nbr, d, run, tag, who, t)
            heapq.heappush(heap, (t, st["i"], nbr))
            continue
        # trailer
        tr = run["trailer"]
        rf, rw = trailer_free[tr]
        if rf >= INF:
            flags["Double booking"].append(f"{tr} is still sitting at {trailer_where[tr]} (dropped there); "
                                           f"{tag} can't use it; run skipped (never came back: waited 9:59 for it)")
            events.append((t, f"{tag}: {tr} is still at {trailer_where[tr]}; run skipped"))
            heapq.heappush(heap, (t, st["i"], nbr))
            continue
        avail = rf
        if trailer_where[tr] != wh_first:
            avail = max(rf, doors_open) + R["yard_move_minutes"]
        if rw and rw != who and rf <= need and need - rf < R["trailer_slack_minutes"]:
            flags["Tight"].append(f"{tr} is due back from {rw} at {fmt(rf)}, only {dur(need - rf)} "
                                  f"before {tag} needs it")
        if rf > need and rw and rw != who:
            flags["Double booking"].append(f"{tr} was still out with {rw} until {fmt(rf)}; "
                                           f"{tag} was ready at {fmt(need)} and waited {dur(rf - need)} for it")
            events.append((t, f"{tag}: trailer {tr} is still out with {rw}"))
        ready = max(doors_open, avail)
        if c102_ready and any(s["store"] == "C102" for s in run["stops"]):
            ready = max(ready, c102_ready)
        # first warehouse load (may be preloaded before the driver gets there)
        want = ready
        if run.get("leave"):  # warehouse times the loading to finish just before the truck leaves
            want = max(ready, run["leave"] - lead)
        best = min(((dr.earliest(want, R["load_minutes"]), k) for k, dr in enumerate(doors[wh_first])))
        ls, k = best
        doors[wh_first][k].book(ls, R["load_minutes"], tag)
        door_trace[f"{wh_first}{k + 1}"].append((ls, ls + R["load_minutes"], "#"))
        le = ls + R["load_minutes"]
        if le <= t:
            events.append((t, f"{tag}: {tr} preloaded at {wh_first} door {k + 1}; hooks up with "
                              f"{run['tractor']}"))
            trace[nbr].append((t, t + R["hook_minutes"], "#"))
            t += R["hook_minutes"]
        else:
            if le - R["load_minutes"] > t:
                wait(nbr, t, ls)
                door_part = ls - max(t, want)   # time lost only because every door was busy
                if door_part >= 30:
                    flags["Door waits"].append(f"{tag} waited {dur(door_part)} for a free door at {wh_first}")
                if c102_ready and ready == c102_ready and ready > t:
                    events.append((t, f"{tag}: waiting for C102's order (comes in {fmt(c102_ready)})"))
            trace[nbr].append((max(t, ls), le, "#"))
            events.append((max(t, ls), f"{tag}: loading {tr} at {wh_first} door {k + 1}"))
            t = le
        if len(run["wh"]) == 2:  # top off dry at GW
            t = drive(nbr, "PW", "GW", t)
            st["where"] = "GW"
            ts, k2 = min(((dr.earliest(t, R["topoff_minutes"]), j) for j, dr in enumerate(doors["GW"])))
            doors["GW"][k2].book(ts, R["topoff_minutes"], tag)
            door_trace[f"GW{k2 + 1}"].append((ts, ts + R["topoff_minutes"], "#"))
            wait(nbr, t, ts)
            trace[nbr].append((ts, ts + R["topoff_minutes"], "#"))
            events.append((ts, f"{tag}: topping off dry at GW door {k2 + 1}"))
            t = ts + R["topoff_minutes"]
        st["where"] = run["wh"][-1]
        if run.get("leave"):
            if t < run["leave"]:
                events.append((t, f"{tag}: loaded, holding until {fmt(run['leave'])} as planned"))
                trace[nbr].append((t, run["leave"], "h"))
                t = run["leave"]
            elif t > run["leave"] + 15:
                flags["Missed leave times"].append(f"{tag}: planned to leave {fmt(run['leave'])}, "
                                                   f"couldn't leave until {fmt(t)}")
        if st["first"] is None:
            st["first"] = t
        stores = [s["store"] for s in run["stops"]]
        swap_tr = None
        departures.append((t, nbr, run["label"], stores))
        events.append((t, f"{tag} leaves {st['where']} with {tr} ({run['ttype']}) for "
                          f"{' / '.join(stores)}"))
        # stops
        pos = st["where"]
        for s in run["stops"]:
            sid = s["store"]
            if sid not in STORES:
                continue
            S = STORES[sid]
            t = drive(nbr, pos, sid, t)
            pos = sid
            arrive = t
            o, c = window(S["delivery_window"])
            if arrive < o:
                wait(nbr, arrive, o)
                msg = f"{tag} got to {sid} at {fmt(arrive)}, before its window opens ({fmt(o)}); waited {dur(o - arrive)}"
                if o - arrive >= 15:   # a few minutes early is normal, not worth a flag
                    flags["Early arrivals"].append(msg)
                events.append((arrive, msg))
                t = o
            pallets = s["Dg"] + s["Cg"] + s["Fg"]
            if s.get("drop"):
                t, took = do_drop(nbr, run, s, sid, S, tag, who, t, o, c)
                swap_tr = took
                continue
            um = float(S["unload_minutes_live"])
            if pallets <= R["half_unload_max_pallets"]:
                um /= 2
            um *= st["ufac"] * vary(0.9, 1.2)
            if st["new"]:
                um += R["new_driver_extra_minutes"]
            if t < crew and before_crew[sid] + pallets > int(S["receiving_capacity_pallets"]):
                um += R["over_recv_extra_minutes"]
                flags["Store over receiving room"].append(
                    f"{sid}: {before_crew[sid] + pallets} pallets before the 10 PM crew "
                    f"(room for {S['receiving_capacity_pallets']}); unload slower")
            ds = docks[sid].earliest(t, um)
            if ds > t:
                ahead = [w for a, b, w in docks[sid].busy if a < ds and b > t]
                msg = f"{tag} waited {dur(ds - t)} at {sid}'s dock ({', '.join(ahead)} unloading)"
                flags["Dock waits"].append(msg)
                for w_ in ahead:
                    if w_.endswith(" drop"):
                        flags["Drop blocks next delivery"].append(
                            f"{sid}: {w_[:-5]}'s dropped trailer wasn't unloaded by the stockers before "
                            f"{tag} arrived; it waited {dur(ds - t)}. Don't drop where the next truck "
                            "needs the dock")
                events.append((t, msg))
                wait(nbr, t, ds)
                dock_trace[sid].append((t, ds, "w"))
            for dt_ in dropped[sid]:
                if dt_["at_dock"] and not dt_["got"] and dt_["empty_at"] <= ds:
                    dt_["at_dock"] = False
                    trace[nbr].append((ds, ds + R["pull_and_park_minutes"], "#"))
                    events.append((ds, f"{tag} pulls the empty {dt_['tr']} off {sid}'s dock and parks it"))
                    ds += R["pull_and_park_minutes"]
            docks[sid].book(ds, um, tag)
            dock_trace[sid].append((ds, ds + um, "U"))
            trace[nbr].append((ds, ds + um, "U"))
            done = ds + um
            tm = R["tight_minutes"]
            if c - tm <= ds <= c:
                flags["Tight"].append(f"{sid}: {tag} starts unloading {fmt(ds)}, within {tm} min of "
                                      f"the window closing ({fmt(c)})")
            if c <= opens + 60 and opens - tm <= done <= opens:
                flags["Tight"].append(f"{sid}: {tag} finishes {fmt(done)}, within {tm} min of the "
                                      "store opening (7:00A)")
            if ds > c:
                flags["Late deliveries"].append(f"{sid}: {tag} started unloading {fmt(ds)}, "
                                                f"after the window closed ({fmt(c)})")
            elif done > opens and c <= opens + 60:
                flags["Late deliveries"].append(f"{sid}: still unloading at {fmt(done)}, after the store opened (7:00A)")
            if ds < crew:
                before_crew[sid] += pallets
            cold_line = cold_ok - R["cold_grace_minutes"]
            if ds < cold_line and s["Cg"] + s["Fg"]:
                S_c, S_f = int(S["cooler_pallets"]), int(S["freezer_pallets"])
                bc, bf = cold_early[sid]
                cold_early[sid][0] += s["Cg"]
                cold_early[sid][1] += s["Fg"]
                over = (max(0, bc + s["Cg"] - S_c) - max(0, bc - S_c)) + \
                       (max(0, bf + s["Fg"] - S_f) - max(0, bf - S_f))
                if over:
                    early_min = cold_ok - ds
                    ph = over * early_min / 60
                    warm[sid].append((over, early_min, ph, tag))
            elif cold_line <= ds < cold_ok and s["Cg"] + s["Fg"]:
                flags["Tight"].append(f"{sid}: {tag}'s cold lands {fmt(ds)}, inside the grace period "
                                      "before midnight")
            store_fault = sid == lo["store"] and c102 != "CALL"
            room = [int(S["receiving_capacity_pallets"]), int(S["cooler_pallets"]), int(S["freezer_pallets"])]
            kept_here = []
            for z, key in enumerate(("Dg", "Cg", "Fg")):
                want = orders.get(sid, [0, 0, 0])[z]
                before = delivered[sid][z]
                extra_now = max(0, before + s[key] - want) - max(0, before - want)
                if extra_now and not store_fault:
                    left_room = max(0, room[z] - extra_kept[sid][z])
                    keep_x = min(extra_now, left_room)
                    extra_kept[sid][z] += keep_x
                    ref = extra_now - keep_x
                    if ref:
                        refused[sid][z] += ref
                        flags["Extra freight refused"].append(
                            f"{sid}: {tag} brought {extra_now} extra {'dry cooler frozen'.split()[z]} "
                            f"pallets; store had room for {keep_x}, refused {ref} (rides back)")
                    delivered[sid][z] += s[key] - ref
                    kept_here.append(s[key] - ref)
                else:
                    delivered[sid][z] += s[key]
                    kept_here.append(s[key])
            for z, key in enumerate(("Dx", "Cx", "Fx")):
                rejected[sid][z] += s.get(key, 0)
            events.append((ds, f"{tag} unloading at {sid} {S['name']}: "
                               f"D{s['Dg']} C{s['Cg']} F{s['Fg']} ({dur(um)})"))
            t = done
        # back to the next run's warehouse, or GW at the end
        nxt = next((r for r in d["runs"][st["i"]:] if not r.get("skip")), None)
        home = nxt["wh"][0] if nxt else "GW"
        t0 = t
        t = drive(nbr, pos, home, t)
        last_drop = run["stops"][-1].get("drop")
        if last_drop and swap_tr is None:
            bobtail_min.append((tag, t - t0))
            events.append((t0, f"{tag} heads back bobtail (no trailer)"))
        st["where"] = home
        events.append((t, f"{tag} back at {home}" + ("" if nxt else ", done for the night")))
        tractor_free[run["tractor"]] = (t, who)
        if not last_drop:
            trailer_free[tr] = (t, who)
            trailer_where[tr] = home
        elif swap_tr:
            trailer_free[swap_tr] = (t, who)
            trailer_where[swap_tr] = home
            events.append((t, f"{tag} brings the empty {swap_tr} home"))
        work = [a for a, b, ch in trace[nbr][trace_mark:] if ch in "-#U"]
        run_spans[nbr].append((min(work) if work else t, t, run["label"]))
        st["t"] = t
        st["last"] = t
        heapq.heappush(heap, (t, st["i"], nbr))

    # ---- after the night
    for sid, lst in dropped.items():
        for x in lst:
            if not x["got"]:
                flags["Trailers left at stores"].append(
                    f"{x['tr']} still at {sid} (dropped by {x['by']}, empty about {fmt(x['empty_at'])}); "
                    "picked up tomorrow, one fewer trailer for the next night")
    for tag_, m in bobtail_min:
        flags["Bobtail runs"].append(f"{tag_}: {dur(m)} driving with no trailer")
    warm_total = 0.0
    for sid, items in warm.items():
        for over, em, ph, who in items:
            warm_total += ph
            flags["Warm dock (cold too early)"].append(
                f"{sid}: {who} landed {over} cold pallets over the store's cooler/freezer room "
                f"{dur(em)} before midnight = {ph:.1f} pallet-hours")
    if not c102:
        if delivered["C102"] == [0, 0, 0]:
            flags["C102 handling"].append("C102 Mill Road got nothing tonight and was never called; "
                                          "counts against you")
        else:
            flags["C102 handling"].append("C102 got a guessed load without a CALL / LAST WEEK / MINIMUM decision")

    # driver hours
    dtable = []
    for nbr in dorder:
        if nbr not in dstate:
            continue
        st, d = dstate[nbr], drivers[nbr]
        on = st["last"] - d["start"] if d["runs"] else 0
        busy = sum(b - a for a, b, ch in trace[nbr] if ch in "-#U")
        # 8-hour guarantee (Wayne 12/4): a driver who reports is paid at least 8 hours and stays
        # on the clock, so unworked guarantee time is idle too
        idle = max(0, max(on, R["straight_time_minutes"]) - busy)
        dtable.append((nbr, d["name"], d["start"], st["last"], on, st["drive"], len(d["runs"]), idle))
        # Wayne 12/4: idle only matters when the driver is into overtime
        ot = on - R["straight_time_minutes"]
        if ot > 0 and idle > R["idle_allowance_minutes"]:
            flags["Idle over allowance"].append(
                f"{nbr} {d['name']}: on overtime ({dur(ot)}) with {dur(idle)} idle on the clock "
                f"(allowance {dur(R['idle_allowance_minutes'])}), {dur(idle - R['idle_allowance_minutes'])} over")
        if st["drive"] > R["max_driving_minutes"]:
            flags["Driver hours"].append(f"{nbr} {d['name']}: {dur(st['drive'])} driving (limit 10:00)")
        if on > R["max_on_duty_minutes"]:
            flags["Driver hours"].append(f"{nbr} {d['name']}: {dur(on)} on duty (limit 15:00)")

    # ---- overtime that an idle driver could have covered
    stm = R["straight_time_minutes"]
    worked = {}
    window8 = {}
    busy_iv = {}
    for nbr in dstate:
        segs = [(a, b) for a, b, ch in trace[nbr] if ch in "-#U"]
        busy_iv[nbr] = segs
        worked[nbr] = sum(b - a for a, b in segs)
        window8[nbr] = (drivers[nbr]["start"], drivers[nbr]["start"] + stm)
    cover = []   # (minutes of OT, OT driver, run, who could have covered)
    for nbr in dstate:
        on_start = drivers[nbr]["start"]
        ot_from = on_start + stm
        for a, b, label in run_spans[nbr]:
            ot_part = max(0, b - max(a, ot_from))
            if ot_part <= 0:
                continue
            dlen = b - a
            helpers = []
            for x in dstate:
                if x == nbr:
                    continue
                w0, w1 = window8[x]
                free = all(e <= a or s_ >= b for s_, e in busy_iv[x])
                if a >= w0 and b <= w1 and free and worked[x] + dlen <= stm:
                    helpers.append(f"{x} {drivers[x]['name']}")
            helpers += [f"{x} {DRIVERS[x]['name']} (no runs)" for x in unused]
            if helpers:
                cover.append((ot_part, f"{nbr} {drivers[nbr]['name']}", label, helpers[0]))
    cover_total = sum(c[0] for c in cover)
    for m, who_, label, helper in cover:
        flags["Overtime an idle driver could cover"].append(
            f"{who_} {label} ({dur(m)} of overtime): {helper} was idle "
            f"inside their 8 hours and could have run it")

    for n_ in unused:   # fixed roster: unused drivers are still paid their 8 hours
        dtable.append((n_, DRIVERS[n_]["name"], None, None, 0, 0, 0, R["straight_time_minutes"]))

    return {"night": night, "issues": issues, "events": sorted(events, key=lambda e: e[0]),
            "flags": flags, "orders": orders, "delivered": delivered, "rejected": rejected,
            "dtable": dtable, "trace": trace, "door_trace": door_trace, "dock_trace": dock_trace,
            "drivers": drivers, "dorder": dorder, "c102": c102, "seed": seed, "flat": flat,
            "warm_total": warm_total, "work_est": estimate_work(orders, R), "refused": refused,
            "cover_total": cover_total, "cold_early": {k: list(v) for k, v in cold_early.items()},
            "departures": departures, "bobtail_total": sum(m for _, m in bobtail_min)}


def estimate_work(orders, R):
    """Rough driver work the night needs (Wayne 12/4: nights are sized to 90-120% of the
    drivers' guaranteed 8 hours). One load per 24 pallets; each load = hook up + drive out and
    back from GW + unload. Average times, average driver."""
    import math
    total = 0.0
    for sid, (d, c, f) in orders.items():
        if sid not in STORES:
            continue
        pallets = d + c + f
        loads = max(1, math.ceil(pallets / 24))
        S = STORES[sid]
        for i in range(loads):
            on = min(24, pallets - 24 * i)
            um = float(S["unload_minutes_live"]) / (2 if on <= R["half_unload_max_pallets"] else 1)
            total += R["hook_minutes"] + 2 * TT[("GW", sid)] + um
    return total


def check_run(nbr, run, issues, flags):
    tag = f"{nbr} {run['label']} (line {run['line']})"
    if run["tractor"] is None or run["tractor"] not in UNITS or UNITS[run["tractor"]]["type"] != "tractor":
        issues.append(("PLAN", f"{tag}: no valid tractor ({run['tractor']}); run skipped"))
        run["skip"] = True
        return
    if run["tractor"] == "T08":
        issues.append(("INFO", f"{tag}: using the spare tractor T08"))
    if run.get("bobtail"):
        run["ttype"] = "bobtail"
        run["wh"] = ["GW"]
        run["trailer"] = None
        for st_ in run["stops"]:
            for z in "DCF":
                st_[z + "g"] = st_[z + "x"] = 0
        return
    tr = run["trailer"]
    if tr is None or tr not in UNITS or UNITS[tr]["type"] == "tractor":
        issues.append(("PLAN", f"{tag}: no valid trailer ({tr}); run skipped"))
        run["skip"] = True
        return
    ttype = UNITS[tr]["type"]
    run["ttype"] = ttype
    cap = int(UNITS[tr]["capacity_pallets"])
    word = run["typeword"]
    if word:
        expect = {"DRY": "dry van", "VAN": "dry van", "REEFER": "reefer",
                  "MULTI": "multi-temp reefer", "MULTI-TEMP": "multi-temp reefer"}[word]
        if expect != ttype:
            issues.append(("PLAN", f"{tag}: you wrote '{word.lower()}' but {tr} is a {ttype}"))
    temp = run["temp"]
    tot = {"D": 0, "C": 0, "F": 0}
    for s in run["stops"]:
        if s["store"] not in STORES:
            issues.append(("PLAN", f"{tag}: no such store {s['store']}"))
        for z in "DCF":
            tot[z] += s[z]
    if ttype == "reefer" and temp is None:
        temp = "FROZEN" if tot["F"] and not (tot["C"] or tot["D"]) else "COOL"
        pass  # the game sets it from the freight (Wayne 12/4)
    run["temp"] = temp
    # what this trailer can't carry
    bad = {"D": False, "C": False, "F": False}
    if ttype == "dry van":
        bad["C"] = bad["F"] = True
    elif ttype == "reefer" and temp == "COOL":
        bad["F"] = True
    elif ttype == "reefer" and temp == "FROZEN":
        bad["D"] = bad["C"] = True
    names = {"D": "dry", "C": "cooler", "F": "frozen"}
    for z in "DCF":
        if bad[z] and tot[z]:
            setting = f" set {temp}" if ttype == "reefer" else ""
            where = "PW" if z in "CF" else "GW"
            flags["Load mistakes"].append(f"{tag}: {tot[z]} {names[z]} pallets planned on {tr} ({ttype}{setting}); "
                                          f"{where} won't load them there, so they stayed behind")
    # capacity: warehouse loads last stop first, so the FIRST stop gets cut
    total = sum(tot[z] for z in "DCF" if not bad[z])
    if total > cap:
        flags["Load mistakes"].append(f"{tag}: {total} pallets planned on {tr}, room for {cap}; "
                                      f"{total - cap} left on the dock (cut from the first stop)")
    over = max(0, total - cap)
    for s in run["stops"]:
        for z in "DCF":
            g = 0 if bad[z] else s[z]
            s[z + "x"] = s[z] - g
            s[z + "g"] = g
        for z in "DCF":
            cut = min(over, s[z + "g"])
            s[z + "g"] -= cut
            s[z + "x"] += cut
            over -= cut
    # where it has to load
    good = {z: 0 if bad[z] else tot[z] for z in "DCF"}
    need_pw, need_gw = good["C"] + good["F"] > 0, good["D"] > 0
    want = ["PW"] * need_pw + ["GW"] * need_gw or ["GW"]
    run["wh"] = want  # the game works out where it loads (Wayne 12/4); anything typed is ignored
    # Wayne 12/4: only a FULL trailer going to one store gets dropped. On a multi-stop run the
    # last stop is a small unload, and the route already has the earlier unloads in its time.
    last = run["stops"][-1]
    if last.get("drop"):
        loaded = sum(last[z + "g"] for z in "DCF")
        if len(run["stops"]) > 1 or loaded < cap:
            issues.append(("PLAN", f"{tag}: DROP only for a full trailer going to one store "
                                   f"({loaded} of {cap} pallets{', multi-stop run' if len(run['stops']) > 1 else ''}); "
                                   "treated as a live unload"))
            last["drop"] = False


# ------------------------------------------------------------------ report
def box(lines):
    out = ["+" + "-" * (W - 2) + "+"]
    for ln in lines:
        if ln == "-":
            out.append("|" + "-" * (W - 2) + "|")
        else:
            while len(ln) > W - 4:  # wrap long lines
                cut = ln.rfind(" ", 0, W - 4)
                cut = cut if cut > 20 else W - 4
                out.append("| " + ln[:cut].ljust(W - 4) + " |")
                ln = "    " + ln[cut:].lstrip()
            out.append("| " + ln.ljust(W - 4) + " |")
    out.append("+" + "-" * (W - 2) + "+")
    return "\n".join(out)


def timeline(rows, t0=parse_time("6:00P"), t1=parse_time("8:00A"), step=15):
    n = int((t1 - t0) / step)
    head = " " * 10 + "".join((fmt(t0 + i * step)[:-4].rjust(2) + fmt(t0 + i * step)[-1]).ljust(4)
                              if i % 4 == 0 else "" for i in range(n))
    marks = " " * 10 + "".join("|" if i % 4 == 0 else " " for i in range(n))
    out = [head.rstrip()[:W - 4], marks[:W - 4]]
    prio = {"w": 4, "U": 3, "#": 2, "-": 1, "h": 1, ".": 0}
    for label, segs in rows:
        cells = ["."] * n
        for a, b, ch in segs:
            for i in range(n):
                cs, ce = t0 + i * step, t0 + (i + 1) * step
                if a < ce and b > cs and prio[ch] >= prio[cells[i]]:
                    cells[i] = ch
        out.append(f"{label:<10}" + "".join(cells))
    return out


def event_value(cat, text):
    """(key, size) for a barred event: key = who/where it happened, size = minutes or pallets."""
    who = re.search(r"(D\d\d \S+ \S+ R\d+)", text)
    store = re.search(r"\b([ABCD]\d{3})\b", text)
    key = (who.group(1) if who else "", store.group(1) if store else "")
    if cat == "Store over receiving room":
        m = re.search(r": (\d+) pallets before.*room for (\d+)", text)
        return (("", key[1]), int(m.group(1)) - int(m.group(2))) if m else (key, 0)
    if cat == "Missed leave times":
        m = re.search(r"leave (\S+), couldn't leave until (\S+)", text)
        if m:
            v = parse_time(m.group(2)) - parse_time(m.group(1))
            return key, v + 1440 if v < -600 else v
        return key, 0
    m = {"Dock waits": r"waited (\d+:\d\d) at", "Door waits": r"waited (\d+:\d\d) for a free door",
         "Early arrivals": r"waited (\d+:\d\d)$", "Double booking": r"waited (\d+:\d\d) for it"}[cat]
    mm = re.search(m, text)
    if not mm:
        return key, 0
    h, mi = mm.group(1).split(":")
    return key, int(h) * 60 + int(mi)


def band_events(res, cat):
    """Label each event FREE / MINOR / MAJOR. Planned problems (they show on the average-time
    plan) use the bar as is; problems that only came from the night's delays get double the
    free amount."""
    free, minor = res["night"]["bars"][cat]
    planned = {event_value(cat, t)[0] for t in res.get("plan_flags", {}).get(cat, [])}
    out = []
    for t in res["flags"].get(cat, []):
        key, v = event_value(cat, t)
        is_planned = key in planned
        f_ = free if is_planned else free * 2
        b = "FREE" if v <= f_ else "MINOR" if v <= max(minor, f_) else "MAJOR"
        out.append((b, ("" if is_planned else "(delay) ") + t))
    return out


def report(res, plan_name, plan_text):
    L = []
    night = res["night"]
    var = "averages only (--flat)" if res["flat"] else f"normal ups and downs, seed {res['seed']}"
    L.append(box([f"SHIFT REPORT     {night['name']}     ({night['difficulty']})",
                  f"Plan: {plan_name}",
                  f"Times: {var}"]))
    L.append("")
    L.append("YOUR PLAN (as typed)")
    L.append("-" * W)
    L += [ln.rstrip("\n") for ln in plan_text]
    L.append("-" * W)
    L.append("")
    if res["issues"]:
        L.append(box(["PLAN CHECKS (found before the night started)", "-"] +
                     [f"[{k}] {t}" for k, t in res["issues"]]))
        L.append("")
    pw = res.get("planner") or []
    L.append(box(["PLANNER WARNINGS (what the planning screen shows, on average times)", "-"] +
                 (pw if pw else ["none"])))
    L.append("")

    # store results
    sl = ["DELIVERIES BY STORE (pallets D/C/F)", "-",
          "Store  Ordered    Delivered  Left behind  Status", "-"]
    shortc = missedc = 0
    for sid in sorted(set(res["orders"]) | {"C102"}, key=lambda x: x):
        o = res["orders"].get(sid, [0, 0, 0])
        dv = res["delivered"].get(sid, [0, 0, 0])
        rj = res["rejected"].get(sid, [0, 0, 0])
        diff = [dv[i] - o[i] for i in range(3)]
        if sid == "C102" and not res["c102"]:
            status = "NO ORDER, never called" + (" (sent a guess)" if sum(dv) else "")
            shortc += 0 if sum(dv) else 1
            missedc += 0 if sum(dv) else 1
        elif dv == [0, 0, 0] and sum(o):
            status = "NOTHING DELIVERED"
            shortc += 1
            missedc += 1
        elif all(x == 0 for x in diff):
            rf = res["refused"].get(sid, [0, 0, 0])
            status = "complete" + (" (REFUSED extra " + " ".join(f"{z}{rf[i]}" for i, z in enumerate("DCF") if rf[i]) + ")" if sum(rf) else "")
        else:
            sh = " ".join(f"{z}{-diff[i]}" for i, z in enumerate("DCF") if diff[i] < 0)
            ex = " ".join(f"{z}{diff[i]}" for i, z in enumerate("DCF") if diff[i] > 0)
            rf = res["refused"].get(sid, [0, 0, 0])
            rfs = " ".join(f"{z}{rf[i]}" for i, z in enumerate("DCF") if rf[i])
            status = " ".join(x for x in (f"SHORT {sh}" if sh else "", f"EXTRA {ex}" if ex else "",
                                          f"REFUSED {rfs}" if rfs else "") if x)
            if sh:
                shortc += 1
        tri = lambda v: f"{v[0]:>2}/{v[1]:>2}/{v[2]:>2}"
        lb = tri(rj) if sum(rj) else "    -   "
        sl.append(f"{sid}   {tri(o)}   {tri(dv)}   {lb}     {status}")
    L.append(box(sl))
    L.append("")

    # drivers
    dl = ["DRIVERS (hours:minutes)", "-",
          "Driver         Start   Done  OnDty Drive  Idle    OT  Paid Runs", "-"]
    tot_ot = tot_idle = tot_paid = 0
    stm = night["rules"]["straight_time_minutes"]
    for nbr, name, s, e, on, drv, nr, idle in res["dtable"]:
        ot = max(0, on - stm)
        paid = max(on, stm) + 0.5 * ot   # 8-hour guarantee, overtime at 1.5x
        tot_ot += ot
        tot_idle += idle
        tot_paid += paid
        dl.append(f"{nbr} {name:<10}{fmt(s) if s is not None else '-':>7}{fmt(e) if nr else '-':>7} "
                  f"{dur(on):>5} {dur(drv):>5} "
                  f"{dur(idle):>5} {dur(ot):>5} {dur(paid):>5}  {nr}")
    dl += ["-", "Paid = at least 8 hours (guarantee) + overtime past 8 at 1.5x.",
           f"Idle counts against you only for drivers on overtime (allowance "
           f"{dur(night['rules']['idle_allowance_minutes'])}, PT)."]
    L.append(box(dl))
    L.append("")

    # timeline
    rows = [(f"{n} {res['drivers'][n]['name'][:5]}", res["trace"][n]) for n in res["dorder"]
            if n in res["trace"]]
    rows += [(f"{k} door", v) for k, v in sorted(res["door_trace"].items())]
    rows += [(f"{k} dock", v) for k, v in sorted(res["dock_trace"].items())]
    edge = parse_time("8:00A")
    late = [f"  {n} {res['drivers'][n]['name']} works until {fmt(max(b for _, b, _ in res['trace'][n]))}"
            for n in res["dorder"] if res["trace"].get(n) and max(b for _, b, _ in res["trace"][n]) > edge]
    if late:
        late = ["-", "Past the right edge (8:00A):"] + late
    tl = ["NIGHT TIMELINE (15 min per mark)", "-"] + timeline(rows) + late + \
         ["-", "# load/hook  - driving  U unloading  w waiting  h holding (planned)",
          ". idle/off"]
    L.append(box(tl))
    L.append("")

    # scorecard
    f = res["flags"]
    cats = ["Late deliveries", "Load mistakes", "Extra freight refused", "Overtime an idle driver could cover",
            "Trailers left at stores", "Bobtail runs", "Drop blocks next delivery", "Schedule rule", "Double booking", "Dock waits", "Door waits",
            "Early arrivals", "Warm dock (cold too early)", "Store over receiving room",
            "Driver hours", "Idle over allowance", "C102 handling", "Missed leave times"]
    sc = ["SCORECARD", "-"]
    sc.append(f"{'Stores short or missed':<30} {shortc}")
    bars = res["night"].get("bars", {})
    for c in cats:
        if c in bars and f.get(c):
            bd = band_events(res, c)
            cnt = {k: sum(1 for b, _ in bd if b == k) for k in ("FREE", "MINOR", "MAJOR")}
            sc.append(f"{c:<30} {len(bd)}  ({cnt['FREE']} free, {cnt['MINOR']} minor, {cnt['MAJOR']} major)")
        else:
            sc.append(f"{c:<30} {len(f.get(c, []))}")
    sc.append(f"{'Warm dock pallet-hours':<30} {res['warm_total']:.1f}")
    sc.append(f"{'Idle on the clock (all)':<30} {dur(tot_idle)}")
    sc.append(f"{'Overtime (hours past 8)':<30} {dur(tot_ot)}")
    sc.append(f"{'Paid driver hours (OT x1.5)':<30} {dur(tot_paid)}")
    sc.append(f"{'Bobtail driving (no trailer)':<30} {dur(res['bobtail_total'])}")
    slight = night["rules"]["coverable_ot_slight_minutes"]
    plan_cov = res.get("plan_cover_total", res["cover_total"])
    verdict = ("none" if plan_cov == 0 else
               f"slight, no problem (under {dur(slight)})" if plan_cov < slight else "DOCKED: your plan")
    sc.append(f"{'OT an idle driver could cover':<30} {dur(plan_cov)} on the plan ({verdict})")
    extra = res["cover_total"] - plan_cov
    if extra > 0:
        sc.append(f"{'':<30} +{dur(extra)} more tonight from delays (not your fault)")
    n = len(res["dtable"])
    guar = n * stm
    est = res["work_est"]
    worked = sum(max(0, max(on, stm) - idle) for _, _, _, _, on, _, _, idle in res["dtable"])
    sc += ["-", "NIGHT LOAD (target: work = 90% to 120% of the drivers' 8 hours)",
           f"{'Drivers on the roster':<30} {n}  x 8:00 = {dur(guar)}",
           f"{'Work the orders need (est.)':<30} {dur(est)}  = {100 * est / guar:.0f}% of 8-hour time" if guar else "",
           f"{'Work your plan used':<30} {dur(worked)}  = {100 * worked / guar:.0f}% of 8-hour time" if guar else ""]
    L.append(box(sc))
    L.append("")
    L.append(box(grade_box(res, shortc - missedc, missedc, tot_ot, tot_paid, worked, guar, est)))
    L.append("")
    for c in cats + ["Tight"]:
        if f.get(c):
            if c in bars:
                fr, mi = bars[c]
                unit = "pallets" if c == "Store over receiving room" else "min"
                head = f"{c.upper()}  (free up to {fr}, minor up to {mi} {unit})"
                L.append(box([head, "-"] + [f"[{b}] {t}" for b, t in band_events(res, c)]))
            else:
                L.append(box([c.upper(), "-"] + f[c]))
            L.append("")

    # log
    L.append("NIGHT LOG")
    L.append("-" * W)
    for t, e in res["events"]:
        L.append(f"{fmt(t):>7}  {e}")
    L.append("-" * W)
    L.append("")
    L.append(box(["POPS SAYS", "-"] + pops(res, shortc)))
    return "\n".join(L) + "\n"


def grade_box(res, shortc, missedc, tot_ot, tot_paid, worked, guar, est):
    G = res["night"]["grading"]
    R = res["night"]["rules"]
    f = res["flags"]
    bk = dict(G["buckets"])
    lose = {k: [] for k in bk}   # bucket -> (points, why)
    protected = 0                # deductions bonus can't cancel

    # Stores served
    late = len(f.get("Late deliveries", []))
    if shortc:
        lose["Stores served"].append((shortc * G["short_store"], f"{shortc} store(s) short"))
    if missedc:
        lose["Stores served"].append((missedc * G["missed_store"], f"{missedc} store(s) missed"))
        protected += missedc * G["missed_store"]
    if late:
        lose["Stores served"].append((late * G["late_delivery"], f"{late} late deliver(ies)"))
    if not res["c102"]:
        lose["Stores served"].append((G["c102_never_called"], "Mill Road never called"))
    # Cost
    # cost goal = Pops' plan (pops_plan.py) when it has been computed; else the rough stand-in
    par = res["night"].get("pops_par_minutes") or guar + 1.5 * max(0, 1.2 * est - guar)
    over_pct = 100 * (tot_paid - par) / par if par else 0
    if over_pct > G["cost_free_pct"]:
        p = int((over_pct - G["cost_free_pct"]) // G["cost_pct_per_point"]) + 1
        lose["Cost"].append((p, f"paid hours {over_pct:.0f}% over Pops' plan ({dur(par)})"))
    idle_ot = len(f.get("Idle over allowance", []))
    if idle_ot:
        lose["Cost"].append((idle_ot * G["idle_on_ot"], f"{idle_ot} driver(s) idle on overtime"))
    pc = res.get("plan_cover_total", res["cover_total"])
    if pc >= R["coverable_ot_slight_minutes"]:
        lose["Cost"].append((int(pc // G["cover_ot_minutes_per_point"]),
                             f"{dur(pc)} overtime an idle driver could cover"))
    # Freight care
    lm = len(f.get("Load mistakes", []))
    if lm:
        lose["Freight care"].append((lm * G["load_mistake"], f"{lm} load mistake(s)"))
    wp = int(res["warm_total"] // G["warm_pallet_hours_per_point"])
    if wp:
        lose["Freight care"].append((wp, f"warm dock {res['warm_total']:.0f} pallet-hours"))
    rf = len(f.get("Extra freight refused", []))
    if rf:
        lose["Freight care"].append((rf * G["refused"], f"{rf} extra-freight refusal(s)"))
    # Smooth night (the barred items)
    mi = ma = 0
    for c in res["night"].get("bars", {}):
        if c.startswith("_") or not f.get(c):
            continue
        for b, _ in band_events(res, c):
            mi += b == "MINOR"
            ma += b == "MAJOR"
    if mi or ma:
        lose["Smooth night"].append((mi * G["bar_minor"] + ma * G["bar_major"], f"{mi} minor, {ma} major"))
    # Rules
    dh = len(f.get("Driver hours", []))
    if dh:
        lose["Rules"].append((dh * G["driver_hours"], f"{dh} driver over hours (write-up)"))
        protected += min(bk["Rules"], dh * G["driver_hours"])
    if not G.get("bonus_covers_cost", True):   # Wayne 12/5: bonus can't give back cost points
        protected += min(bk["Cost"], sum(p for p, _ in lose["Cost"]))

    lines = ["NIGHT GRADE  (draft weights, playtest numbers)", "-",
             f"{'Bucket':<16}{'Max':>4}{'Score':>7}   Lost points for", "-"]
    base = 0
    for k, mx in bk.items():
        lost = sum(p for p, _ in lose[k])
        got = max(0, mx - lost)
        base += got
        why = "; ".join(w for _, w in lose[k]) or "-"
        lines.append(f"{k:<16}{mx:>4}{got:>7}   {why}")
    lines.append("-")

    # bonus (Wayne 12/4)
    bonus = []
    if shortc == 0 and missedc == 0 and late == 0:
        bonus.append((3, "clean sweep"))
    if tot_paid < par:
        bonus.append((min(5, int((100 * (par - tot_paid) / par) // 2)), "beat Pops' plan on paid hours"))
    if guar and est / guar > 1.0 and tot_ot == 0:
        bonus.append((2, "no overtime on a heavy night"))
    c102_ok = (res["c102"] == "CALL" and res["delivered"].get("C102", [0, 0, 0]) == res["orders"].get("C102")
               and not any("C102" in t for t in f.get("Late deliveries", [])))
    if c102_ok:
        bonus.append((2, "late order handled"))
    if not any(sum(v) for v in res["cold_early"].values()):
        bonus.append((2, "all cold landed after midnight"))
    if guar and est / guar < 1.0:
        far = {sid for sid, S in STORES.items() if S["distance_group"] == "far"}
        tr = sum(1 for t, nbr, lab, stores in res["departures"]
                 if "new" in DRIVERS[nbr]["route_knowledge"].lower() and far & set(stores))
        if tr:
            bonus.append((min(2, tr), "trained a newer driver on a far run"))
    bonus = [(p, w) for p, w in bonus if p > 0]
    btotal = min(G["bonus_cap"], sum(p for p, _ in bonus))
    lost_total = 100 - base
    usable = max(0, lost_total - protected)
    used = min(btotal, usable)
    grade = min(100, base + used)
    extra = btotal - used if protected == 0 else 0
    letter = next(L_ for cut, L_ in G["letters"] if grade >= cut)
    lines.append(f"{'Score':<20}{base:>4}")
    lines.append(f"{'Bonus':<20}{'+' + str(btotal):>4}   " +
                 (", ".join(f"{w} +{p}" for p, w in bonus) if bonus else "-"))
    if protected and btotal > used:
        lines.append(f"{'':<24}   (bonus can't cancel missed stores, write-ups or cost)")
    lines.append(f"{'Night grade':<20}{grade:>4}   {letter}")
    lines.append(f"{'Extra credit':<20}{extra:>4}   (career report / best nights)")
    return lines


def pops(res, shortc):
    f = res["flags"]
    out = []
    if f.get("Load mistakes"):
        out.append("Kid, cold freight on the wrong trailer is money in the dumpster. "
                   "Frozen rides in a freezer, period.")
    if shortc:
        out.append(f"{shortc} store(s) came up short tonight. Tick 'em off the order sheet "
                   "before you hit Start.")
    if f.get("Double booking"):
        out.append("You gave the same rig to two drivers. One of 'em sat around waiting.")
    if f.get("Dock waits"):
        out.append("Trucks stacked up at a one-dock store. Space 'em out.")
    if f.get("Early arrivals"):
        out.append("Somebody sat in a parking lot waiting for a window to open. "
                   "That's paid time doing nothing.")
    if f.get("Warm dock (cold too early)"):
        out.append("Cold stuff sitting on a warm back room before midnight. Bring it later.")
    if f.get("Idle over allowance"):
        out.append("Drivers standing around on the clock. I pay 'em to drive, not to drink coffee.")
    if f.get("C102 handling"):
        out.append("Mill Road. Call 'em next time.")
    if f.get("Driver hours"):
        out.append("You ran a driver past their hours. That's a write-up, kid.")
    if not out:
        out.append("Clean night, kid. Now do it with fewer hours.")
    return out


PLANNER_CATS = ["Double booking", "Tight", "Late deliveries", "Warm dock (cold too early)",
                "Dock waits", "Missed leave times", "Driver hours", "Overtime an idle driver could cover",
                "Drop blocks next delivery"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--flat", action="store_true")
    ap.add_argument("--night", default="night_01.json")
    a = ap.parse_args()
    res = simulate(a.plan, a.seed, a.flat, a.night)
    avg = simulate(a.plan, 1, True, a.night)
    res["planner"] = [f"[{c}] {t}" for c in PLANNER_CATS for t in avg["flags"].get(c, [])]
    res["plan_cover_total"] = avg["cover_total"]
    res["plan_flags"] = avg["flags"]
    with open(a.plan, encoding="utf-8") as fh:
        text = fh.readlines()
    name = os.path.splitext(os.path.basename(a.plan))[0]
    out = report(res, os.path.basename(a.plan), text)
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    suffix = "_flat" if a.flat else ("" if a.seed == 1 else f"_seed{a.seed}")
    if a.night != "night_01.json":
        suffix += "_" + os.path.splitext(a.night)[0].replace("night_01_", "")
    path = os.path.join(HERE, "results", f"{name}{suffix}_report.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(out)
    print(out)
    print(f"Saved: {path}")


if __name__ == "__main__":
    main()
