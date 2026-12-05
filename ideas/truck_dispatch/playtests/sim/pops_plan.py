"""Pops' plan: the computed cost goal (target) for a night.

Wayne 12/4: the cost goal is calculated from the night: the work (loads, drive, unload),
the 8 guaranteed hours for every driver on the roster, the fixed limits (doors, trailer types,
cold after midnight, store windows, the weekly start-time window), and the overtime the work
forces. This script builds plans by those rules, runs each one through the simulator on
average times, and keeps the cheapest clean plan. Its paid hours become the target ("par").

Usage:
    python pops_plan.py                 (night_01.json, 600 tries)
    python pops_plan.py --tries 2000
Writes inputs/pops_plan_night_01.txt, results/pops_plan_night_01_report.txt, and stores the
target in night_01.json as "pops_par_minutes".

A prototype heuristic (greedy build + random search), not a perfect optimizer. A real solver
(OR-Tools, research note) can replace it later.
"""
import argparse
import json
import math
import os
import random

import sim_night as S

HERE = os.path.dirname(os.path.abspath(__file__))
CAP = {"van": 24, "cool": 24, "frozen": 24, "multi": 22}
TYPE_OF_UNIT = {"dry van": "van", "reefer": "reefer", "multi-temp reefer": "multi"}


# ------------------------------------------------------------------ loads
def build_loads(orders):
    """Turn store orders into trailer loads. Each load: kind, stops [(store, D, C, F)]."""
    loads = []
    for sid, (d, c, f) in sorted(orders.items()):
        vans, rd = divmod(d, 24)
        for _ in range(vans):
            loads.append({"kind": "van", "stops": [[sid, 24, 0, 0]]})
        if c + f + rd <= 22 and c + f > 0:
            loads.append({"kind": "multi", "stops": [[sid, rd, c, f]]})
            rd = 0
        elif c + f > 0:
            if c + f <= 22:
                loads.append({"kind": "multi", "stops": [[sid, 0, c, f]]})
            else:
                if c:
                    cp = min(c, 24)
                    dd = min(rd, 24 - cp)
                    loads.append({"kind": "cool", "stops": [[sid, dd, cp, 0]]})
                    rd -= dd
                    if c > 24:
                        loads.append({"kind": "cool", "stops": [[sid, 0, c - 24, 0]]})
                if f:
                    loads.append({"kind": "frozen", "stops": [[sid, 0, 0, f]]})
        if rd > 0:
            loads.append({"kind": "van", "stops": [[sid, rd, 0, 0]]})
    return merge_small(loads)


def merge_small(loads):
    """Put small loads of the same kind for nearby stores on one trailer (up to 3 stops)."""
    changed = True
    while changed:
        changed = False
        small = sorted([l for l in loads if sum(sum(s[1:]) for s in l["stops"]) < CAP[l["kind"]]],
                       key=lambda l: -sum(sum(s[1:]) for s in l["stops"]))
        for a in small:
            for b in small:
                if a is b or a["kind"] != b["kind"] or len(a["stops"]) + len(b["stops"]) > 3:
                    continue
                tot = sum(sum(s[1:]) for s in a["stops"] + b["stops"])
                if tot > CAP[a["kind"]]:
                    continue
                last = a["stops"][-1][0]
                first = b["stops"][0][0]
                if last == first or S.TT[(last, first)] > 45:
                    continue
                if "D104" in (last, first):   # day-only store: keep it on its own
                    continue
                a["stops"] += b["stops"]
                loads.remove(b)
                changed = True
                break
            if changed:
                break
    return loads


def timing(load, night):
    """Earliest time the truck should reach its first stop."""
    R = night["rules"]
    first = load["stops"][0][0]
    o, _ = S.window(S.STORES[first]["delivery_window"])
    cold = any(s[2] + s[3] for s in load["stops"])
    t = o
    if cold:
        t = max(t, S.parse_time(R["cold_ok_after"]) - R["cold_grace_minutes"] + 5)
    if any(s[0] == night["late_order"]["store"] for s in load["stops"]):
        t = max(t, S.parse_time(night["late_order"]["freight_ready"]) + 30)
    return t


# ------------------------------------------------------------------ one candidate plan
def make_plan(night, loads, rnd):
    R = night["rules"]
    roster = [n for n in S.DRIVERS if n not in night["called_in"]
              and (S.DRIVERS[n]["difficulty"] == "all" or night["difficulty"] in S.DRIVERS[n]["difficulty"])]
    late = "D18" if "D18" in roster else roster[-1]
    regular = [n for n in roster if n != late]
    base = S.parse_time("7:00P") + 15 * rnd.randint(0, 5)
    start = {n: base + 15 * rnd.randint(0, 8) for n in regular}
    start[late] = S.parse_time("10:00P") + 30 * rnd.randint(0, 8)
    free = dict(start)
    where = {n: "GW" for n in roster}
    paid_hint = {n: 0 for n in roster}
    # trailers by kind
    units = {k: [] for k in ("van", "reefer", "multi")}
    for u, r in S.UNITS.items():
        if r["type"] in TYPE_OF_UNIT:
            units[TYPE_OF_UNIT[r["type"]]].append(u)
    tfree = {u: 0 for k in units for u in units[k]}
    # second and later dry vans at a store come after the 10 PM crew
    seen = {}
    jobs = []
    for l in loads:
        t = timing(l, night)
        sid = l["stops"][0][0]
        if l["kind"] == "van" and len(l["stops"]) == 1:
            seen[sid] = seen.get(sid, 0) + 1
            if seen[sid] > 1:
                t = max(t, S.parse_time(R["crew_start"]) + 5 + 60 * (seen[sid] - 2))
        jobs.append((t + rnd.randint(0, 20), l))
    jobs.sort(key=lambda x: x[0])
    # stores that get only one van before the cold: a full van there may be dropped
    van_count = {}
    for l in loads:
        if l["kind"] == "van" and len(l["stops"]) == 1:
            van_count[l["stops"][0][0]] = van_count.get(l["stops"][0][0], 0) + 1
    runs = {n: [] for n in roster}
    tractors = {n: f"T0{i + 1}" for i, n in enumerate(roster)}
    for t_arr, l in jobs:
        sid0 = l["stops"][0][0]
        wh = "PW" if l["kind"] != "van" else "GW"
        drive_out = S.TT[(wh, sid0)]
        unload = sum(float(S.STORES[s[0]]["unload_minutes_live"]) / (2 if sum(s[1:]) <= 12 else 1)
                     for s in l["stops"])
        legs = sum(S.TT[(a[0], b[0])] for a, b in zip(l["stops"], l["stops"][1:]))
        back = S.TT[(l["stops"][-1][0], "GW")]
        best = None
        for n in roster:
            if n == late and sid0 != "D104" and t_arr < S.parse_time("2:00A") and rnd.random() < 0.7:
                continue
            ready = max(free[n], start[n]) + (S.TT[(where[n], wh)] if where[n] != wh else 0)
            leave = max(ready + 40, t_arr - drive_out)
            end = leave + drive_out + unload + legs + back
            over = max(0, end - (start[n] + 480))
            score = over * 1.5 + max(0, leave - ready - 60) * 0.2 + rnd.random() * 20
            if end - start[n] > 840:
                score += 10000
            if best is None or score < best[0]:
                best = (score, n, leave, end)
        _, n, leave, end = best
        ready_n = max(free[n], start[n]) + (S.TT[(where[n], wh)] if where[n] != wh else 0)
        kind_unit = {"van": "van", "cool": "reefer", "frozen": "reefer", "multi": "multi"}[l["kind"]]
        pool = units[kind_unit] or units["multi"]
        u = min(pool, key=lambda x: (tfree[x] > leave - 40, tfree[x]))
        tfree[u] = end + 15
        free[n] = end
        where[n] = "GW"
        drop = (l["kind"] == "van" and len(l["stops"]) == 1 and sum(l["stops"][0][1:]) == 24
                and van_count.get(sid0, 0) == 1 and rnd.random() < 0.6)
        temp = {"cool": " COOL", "frozen": " FROZEN"}.get(l["kind"], "")
        # only hold the truck when it would otherwise get there too early
        arrive = f" ARRIVE {S.fmt(t_arr)}" if t_arr - drive_out > ready_n + 40 else ""
        stops = " / ".join(f"{s[0]}" + "".join(f" {z}{v}" for z, v in zip("DCF", s[1:]) if v)
                           for s in l["stops"]) + (" DROP" if drop else "")
        runs[n].append(f"{tractors[n]} {u}{temp}{arrive}   {stops}")
    lines = [f"C102: CALL", ""]
    for n in roster:
        if not runs[n]:
            continue
        lines.append(f"{n} {S.DRIVERS[n]['name'].split()[0]} start {S.fmt(start[n])}")
        for i, r in enumerate(runs[n], 1):
            lines.append(f"  R{i} {r}")
    return "\n".join(lines) + "\n"


# ------------------------------------------------------------------ scoring a candidate
def evaluate(path, night_file):
    res = S.simulate(path, 1, True, night_file)
    R = res["night"]["rules"]
    stm = R["straight_time_minutes"]
    paid = sum(max(t[4], stm) + 0.5 * max(0, t[4] - stm) for t in res["dtable"])
    f = res["flags"]
    short = sum(1 for sid, o in res["orders"].items() if res["delivered"].get(sid, [0, 0, 0]) != list(o))
    hard = (short + len(f.get("Late deliveries", [])) + len(f.get("Driver hours", []))
            + len(f.get("Load mistakes", [])) + len(f.get("Schedule rule", []))
            + len(f.get("Drop blocks next delivery", [])) + (res["warm_total"] > 0))
    # Wayne 12/5: no driver idle on overtime, no overtime an idle driver could cover;
    # ranked below the real problems: 100 per real problem, 1 per idle item
    idle = len(f.get("Idle over allowance", [])) + (res["cover_total"] >= R["coverable_ot_slight_minutes"])
    hard = hard * 100 + idle
    soft = (len(f.get("Dock waits", [])) + len(f.get("Double booking", []))
            + len(f.get("Missed leave times", [])) + len(f.get("Early arrivals", [])))
    return paid, hard, soft, res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tries", type=int, default=600)
    ap.add_argument("--night", default="night_01.json")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--also", nargs="*", default=[], help="known plans that may set the target")
    a = ap.parse_args()
    night = json.load(open(os.path.join(HERE, a.night), encoding="utf-8"))
    orders = {k: list(v) for k, v in night["orders"].items()}
    lo = night["late_order"]
    orders[lo["store"]] = list(lo["CALL"])
    loads = build_loads(orders)
    rnd = random.Random(a.seed)
    tmp = os.path.join(HERE, "inputs", "_pops_try.txt")
    best = None
    for i in range(a.tries):
        text = make_plan(night, [dict(kind=l["kind"], stops=[list(s) for s in l["stops"]]) for l in loads], rnd)
        with open(tmp, "w", encoding="utf-8") as fh:
            fh.write(text)
        paid, hard, soft, _ = evaluate(tmp, a.night)
        key = (hard, paid + 15 * soft)
        if best is None or key < best[0]:
            best = (key, text, paid, hard, soft)
    # polish: nudge each driver's start time by 15-30 minutes and keep what helps
    import re as _re
    text = best[1]
    for _ in range(3):
        for m in list(_re.finditer(r"^(D\d\d \S+ start )(\S+)$", text, _re.M)):
            for delta in (-30, -15, 15, 30):
                cur = _re.search(_re.escape(m.group(1)) + r"(\S+)", text).group(1)
                new = S.fmt(S.parse_time(cur) + delta)
                cand = text.replace(m.group(1) + cur, m.group(1) + new)
                with open(tmp, "w", encoding="utf-8") as fh:
                    fh.write(cand)
                paid, hard, soft, _ = evaluate(tmp, a.night)
                key = (hard, paid + 15 * soft)
                if key < best[0]:
                    best = (key, cand, paid, hard, soft)
                    text = cand
    # known good plans (hand plans) can set the target if they beat the computed one
    for k in a.also:
        paid, hard, soft, _ = evaluate(k, a.night)
        key = (hard, paid + 15 * soft)
        if key < best[0]:
            body = open(k, encoding="utf-8").read()
            body = body[body.index("C102:"):] if "C102:" in body else body
            best = (key, body, paid, hard, soft)
            print(f"Known plan {os.path.basename(k)} beats the computed plan; using it as the target")
    os.remove(tmp)
    (hard, _), text, paid, hard, soft = best[0], best[1], best[2], best[3], best[4]
    name = "pops_plan_" + os.path.splitext(a.night)[0]
    header = (f"# Pops' plan for {night['name']} (computed by pops_plan.py, {a.tries} tries).\n"
              f"# The cost goal: the cheapest clean plan found. Paid hours {S.dur(paid)}; "
              f"hard problems {hard}, small problems {soft}.\n"
              f"# {len(loads)} trailer loads. Built by the rules: start window + one late starter,\n"
              f"# cold after midnight, late order picked last, drops only full trailers.\n\n")
    out = os.path.join(HERE, "inputs", name + ".txt")
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(header + text)
    if hard == 0:
        night["pops_par_minutes"] = round(paid)
        with open(os.path.join(HERE, a.night), "w", encoding="utf-8", newline="\n") as fh:
            json.dump(night, fh, indent=2)
            fh.write("\n")
    print(f"{len(loads)} loads; best plan: paid {S.dur(paid)}, hard problems {hard}, small {soft}")
    print(f"Saved {out}" + ("" if hard == 0 else "  (NOT clean: par not updated)"))


if __name__ == "__main__":
    main()
