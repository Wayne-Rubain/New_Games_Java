// Batch night simulator (Claude, 2026-12-12). One engine for the Node checker and the browser prototype.
// Time t = minutes after 7:00 PM. Resources: disk initiators (A), tape initiators (T), tape drives, one printer.
(function (root) {
  'use strict';

  // ---------- helpers ----------
  function parseCSV(text) {
    const rows = [];
    let row = [], cell = '', q = false;
    for (let i = 0; i < text.length; i++) {
      const ch = text[i];
      if (q) {
        if (ch === '"' && text[i + 1] === '"') { cell += '"'; i++; }
        else if (ch === '"') q = false;
        else cell += ch;
      } else if (ch === '"') q = true;
      else if (ch === ',') { row.push(cell); cell = ''; }
      else if (ch === '\n' || ch === '\r') {
        if (ch === '\r' && text[i + 1] === '\n') i++;
        row.push(cell); cell = '';
        if (row.length > 1 || row[0] !== '') rows.push(row);
        row = [];
      } else cell += ch;
    }
    if (cell !== '' || row.length) { row.push(cell); rows.push(row); }
    const head = rows.shift().map((h) => h.trim());
    return rows.map((r) => Object.fromEntries(head.map((h, i) => [h, (r[i] || '').trim()])));
  }

  // "9:20P" -> 140, "12:45A" -> 345, "7:00A" -> 720. Returns null if no clock found.
  function clock(s) {
    const m = /(\d{1,2}):(\d{2})\s*([AP])/i.exec(String(s));
    if (!m) return null;
    let h = +m[1] % 12; const mi = +m[2];
    if (m[3].toUpperCase() === 'P') h += 12;
    let t = h * 60 + mi - 19 * 60;
    if (t < -60) t += 24 * 60;
    return t;
  }
  function fmt(t) {
    if (t == null || !isFinite(t)) return '--';
    t = Math.round(t);
    let mins = (19 * 60 + t) % (24 * 60); if (mins < 0) mins += 24 * 60;
    const h24 = Math.floor(mins / 60), m = mins % 60;
    const ap = h24 >= 12 ? 'P' : 'A';
    const h = h24 % 12 === 0 ? 12 : h24 % 12;
    return h + ':' + String(m).padStart(2, '0') + ap;
  }
  function fmtMargin(m) {
    if (m == null || !isFinite(m)) return '--';
    const s = m < 0 ? '-' : '+'; m = Math.abs(Math.round(m));
    return s + Math.floor(m / 60) + ':' + String(m % 60).padStart(2, '0');
  }
  // "~9:20P (9:00P-9:45P)" -> {mode, lo, hi}
  function parseArrival(s) {
    if (!s) return null;
    const mode = clock(s);
    const par = /\(([^)]*)\)/.exec(s);
    let lo = mode, hi = mode;
    if (par) {
      const parts = par[1].split('-');
      if (parts.length === 2) { lo = clock(parts[0]); hi = clock(parts[1]); }
    }
    return { mode, lo, hi };
  }
  function rngFrom(seed) { // mulberry32
    let a = seed >>> 0;
    return function () {
      a |= 0; a = (a + 0x6D2B79F5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function tri(r, lo, mode, hi) {
    if (hi <= lo) return mode;
    const u = r(), c = (mode - lo) / (hi - lo);
    return u < c ? lo + Math.sqrt(u * (hi - lo) * (mode - lo)) : hi - Math.sqrt((1 - u) * (hi - lo) * (hi - mode));
  }

  const EXTERNAL = { 'ONLINES DOWN': 'ONLINES', 'TRANSIT RELEASE': 'TRANSIT', 'ACH TAPE ARRIVES': 'ACHTAPE', 'PAYROLL TAPE ARRIVES': 'PAYROLL' };
  const FORMS_CHANGE = 10;

  // Build job objects from CSV rows.
  function buildJobs(rows) {
    return rows.map((r, i) => {
      const needs = [], cond = [], ext = [];
      for (let n of r.needs.split('+')) {
        n = n.trim(); if (!n) continue;
        if (EXTERNAL[n]) ext.push(EXTERNAL[n]);
        else if (/ if run$/i.test(n)) cond.push(n.replace(/ if run$/i, '').trim());
        else needs.push(n);
      }
      return {
        name: r.job, stream: r.stream, what: r.what_it_does, init: r.init, drives: +r.tape_drives || 0,
        avg: +r.avg_min, low: +r.low_min, high: +r.high_min, needs, cond, ext,
        arrival: parseArrival(r.hold_until), printMin: +r.print_min || 0, forms: r.forms || 'plain',
        restart: r.restart_rule, deferrable: r.deferrable, deadlineText: r.feeds_deadline, order: i,
      };
    });
  }

  // ---------- the simulator ----------
  // scenario: { initA, initT, drives:[{at,cap}], arrivals:{TRANSIT:'9:20P'}, skip:[], notBefore:{job:'9:00P'},
  //   holds:{job:{untilJob, cutoff:'12:45A'}}, priority:[jobs], printOrder:[jobs], printAfter:{job:otherJob},
  //   abends:[{job, atFrac, fixMin, mode:'step'|'top', remainMin}], jams:[{at:'1:40A', lost:20}],
  //   runFactor:{job:1.1}, durations:{job:min}, deadlines:[{name, job, kind:'end'|'print', at:'1:30A'}] }
  // opts: { random:false, seed:1, interactive:false, autoMountMin:4 }
  class Sim {
    constructor(jobsIn, scenario, opts) {
      this.sc = scenario; this.o = Object.assign({ random: false, seed: 1, interactive: false, autoMountMin: 4 }, opts || {});
      this.r = rngFrom(this.o.seed);
      this.t = 0; this.log = []; this.reqSeq = 1;
      this.freeA = scenario.initA || 3; this.freeT = scenario.initT || 2;
      this.driveCapEvents = (scenario.drives || [{ at: 0, cap: 4 }]).map((d) => ({ at: typeof d.at === 'string' ? clock(d.at) : d.at, cap: d.cap }));
      this.driveCap = 4; this.drivesUsed = 0;
      this.flags = {}; this.mounts = []; this.pendingAbends = [];
      this.printer = { cur: null, endAt: 0, forms: 'plain', blockedUntil: 0, queue: [], done: [] };
      this.doublePosted = false; this.extraDelay = 0;
      const skip = new Set(scenario.skip || []);
      const pri = scenario.priority || [];
      this.jobs = {};
      for (const j0 of jobsIn) {
        const j = Object.assign({}, j0);
        j.state = skip.has(j.name) ? 'skip' : 'wait';
        j.pri = pri.indexOf(j.name) >= 0 ? pri.indexOf(j.name) : 100 + j.order;
        const base = scenario.durations && scenario.durations[j.name] != null ? scenario.durations[j.name] : j.avg;
        let d = this.o.random ? tri(this.r, j.low, base, Math.max(j.high, base)) : base;
        if (scenario.runFactor && scenario.runFactor[j.name]) d *= scenario.runFactor[j.name];
        j.dur = d; j.remain = d;
        j.notBefore = scenario.notBefore && scenario.notBefore[j.name] ? clock(scenario.notBefore[j.name]) : 0;
        j.hold = scenario.holds && scenario.holds[j.name] ? Object.assign({}, scenario.holds[j.name]) : null;
        if (j.hold && j.hold.cutoff) j.hold.cutoffT = clock(j.hold.cutoff);
        j.start = null; j.end = null; j.runStart = null; j.printStart = null; j.printEnd = null; j.abends = 0;
        this.jobs[j.name] = j;
      }
      // arrival times for external events
      this.arrive = { ONLINES: 0 };
      const ov = scenario.arrivals || {};
      for (const key of ['TRANSIT', 'ACHTAPE', 'PAYROLL']) {
        if (ov[key] != null && (!this.o.random || (scenario.fixed || []).includes(key))) { this.arrive[key] = clock(ov[key]); continue; }
        const j = Object.values(this.jobs).find((x) => x.ext.includes(key));
        if (!j || !j.arrival) continue;
        let a = j.arrival;
        if (ov[key] != null) { const shift = clock(ov[key]) - a.mode; a = { mode: a.mode + shift, lo: a.lo + shift, hi: a.hi + shift }; }
        this.arrive[key] = this.o.random ? Math.round(tri(this.r, a.lo, a.mode, a.hi)) : a.mode;
      }
      this.abendPlan = (scenario.abends || []).map((a) => Object.assign({ used: false }, a));
      this.jams = (scenario.jams || []).map((j) => ({ at: clock(j.at), lost: j.lost }));
      this.printOrder = scenario.printOrder || [];
      this.printAfter = scenario.printAfter || {};
    }

    emit(type, data) { const e = Object.assign({ t: this.t, type }, data); this.log.push(e); this.out.push(e); return e; }

    depsMet(j) {
      for (const k of j.ext) if (!this.flags[k]) return false;
      for (const n of j.needs) { const d = this.jobs[n]; if (d && d.state !== 'done' && d.state !== 'skip') return false; }
      for (const n of j.cond) { const d = this.jobs[n]; if (d && d.state !== 'done' && d.state !== 'skip') return false; }
      if (this.t < j.notBefore) return false;
      if (j.hold) {
        const u = this.jobs[j.hold.untilJob];
        const released = (u && (u.state === 'done' || u.state === 'skip')) || j.hold.released;
        if (!released) return false;
      }
      return true;
    }

    // Advance one minute. Returns the events of this minute.
    step() {
      this.out = [];
      const t = this.t;
      for (const k in this.arrive) if (!this.flags[k] && this.arrive[k] <= t) { this.flags[k] = true; this.emit('arrive', { what: k }); }
      for (const d of this.driveCapEvents) if (d.at === t) { this.driveCap = d.cap; this.emit('drives', { cap: d.cap }); }
      // hold cutoffs
      for (const j of Object.values(this.jobs)) {
        if (j.hold && !j.hold.released && j.hold.cutoffT != null && t >= j.hold.cutoffT && j.state === 'wait') {
          const u = this.jobs[j.hold.untilJob];
          if (!(u && u.state === 'done')) {
            if (this.o.interactive && j.hold.ask) { if (!j.hold.asked) { j.hold.asked = true; this.emit('cutoff', { job: j.name }); } }
            else { j.hold.released = true; j.hold.cutoffHit = true; this.emit('cutoff', { job: j.name, auto: true }); }
          }
        }
      }
      // mounts finishing
      for (const m of this.mounts) if (!m.done && m.autoAt != null && m.autoAt <= t) { m.done = true; m.by = 'operator'; this.emit('mounted', { job: m.job, id: m.id, by: 'operator' }); }
      // running jobs: mount -> run -> end / abend
      for (const j of Object.values(this.jobs)) {
        if (j.state === 'mount') {
          const mine = this.mounts.filter((m) => m.job === j.name && !m.cleared);
          if (mine.every((m) => m.done)) { mine.forEach((m) => (m.cleared = true)); j.state = 'run'; j.runStart = t; j.endAt = t + j.remain; this.planAbend(j); }
        }
        if (j.state === 'run') {
          if (j.abendAt != null && t >= j.abendAt) this.doAbend(j);
          else if (t >= j.endAt) this.finish(j);
        }
        if (j.state === 'fixing' && t >= j.fixUntil) { j.state = 'wait'; j.notBefore = t; }
      }
      this.stepPrinter();
      this.dispatch();
      this.t++;
      return this.out;
    }

    planAbend(j) {
      j.abendAt = null;
      const a = this.abendPlan.find((x) => x.job === j.name && !x.used);
      if (!a) return;
      if (a.atClock) j.abendAt = Math.max(this.t, clock(a.atClock));
      else j.abendAt = this.t + Math.round(j.remain * (a.atFrac == null ? 0.5 : a.atFrac));
      j.abendRef = a;
    }

    doAbend(j) {
      const a = j.abendRef; a.used = true; j.abends++;
      j.state = 'abend'; j.abendAt = null; j.abendTime = this.t;
      this.release(j);
      const ran = this.t - j.runStart;
      j.doneSoFar = ran;
      this.emit('abend', { job: j.name, code: a.code || 'ABEND', step: a.step || '' });
      if (!this.o.interactive) this.resolveAbend(j.name, { mode: a.mode || 'step', fixMin: a.fixMin || 0, remainMin: a.remainMin });
    }

    // choice: {mode:'step'|'top'|'topRestored', fixMin, remainMin, durMin}
    resolveAbend(name, choice) {
      const j = this.jobs[name];
      if (j.state !== 'abend') return;
      j.state = 'fixing'; j.fixUntil = this.t + (choice.fixMin || 0);
      if (choice.mode === 'step') j.remain = choice.remainMin != null ? choice.remainMin : Math.max(1, j.remain - j.doneSoFar);
      else {
        j.remain = choice.durMin != null ? choice.durMin : j.dur;
        if (choice.mode === 'top' && /NEVER rerun from top/i.test(j.restart)) { this.doublePosted = true; this.emit('double', { job: name }); }
      }
      if (choice.abendAgain) this.abendPlan.push({ job: name, atFrac: choice.abendAgain, fixMin: 0, code: choice.code || 'ABEND', mode: 'top' });
    }

    resolveMount(id, by) {
      const m = this.mounts.find((x) => x.id === id);
      if (m && !m.done) { m.done = true; m.by = by || 'player'; this.emit('mounted', { job: m.job, id, by: m.by }); }
    }

    releaseHold(name) { const j = this.jobs[name]; if (j && j.hold) j.hold.released = true; }

    release(j) {
      if (j.init === 'A') this.freeA++;
      if (j.init === 'T') this.freeT++;
      this.drivesUsed -= j.drives;
    }

    finish(j) {
      j.state = 'done'; j.end = this.t; this.release(j);
      this.emit('end', { job: j.name });
      if (j.printMin > 0) this.printer.queue.push({ job: j.name, min: j.printMin, forms: j.forms, ready: this.t });
    }

    dispatch() {
      const ready = Object.values(this.jobs).filter((j) => j.state === 'wait' && this.depsMet(j)).sort((a, b) => a.pri - b.pri);
      for (const j of ready) {
        if (j.init === 'A' && this.freeA <= 0) continue;
        if (j.init === 'T' && this.freeT <= 0) continue;
        if (j.drives > this.driveCap - this.drivesUsed) continue;
        if (j.init === 'A') this.freeA--;
        if (j.init === 'T') this.freeT--;
        this.drivesUsed += j.drives;
        if (j.start == null) j.start = this.t;
        if (j.drives > 0) {
          j.state = 'mount';
          for (let k = 0; k < j.drives; k++) {
            const id = this.reqSeq++;
            const autoAt = this.o.interactive ? this.t + this.o.autoMountMin : this.t + (this.o.random ? 1 + Math.floor(this.r() * 3) : 2);
            this.mounts.push({ id, job: j.name, autoAt, done: false });
            this.emit('mount', { job: j.name, id });
          }
        } else { j.state = 'run'; j.runStart = this.t; j.endAt = this.t + j.remain; this.planAbend(j); }
        this.emit('start', { job: j.name });
      }
    }

    stepPrinter() {
      const p = this.printer, t = this.t;
      for (const jam of this.jams) if (jam.at === t) {
        if (p.cur) { p.endAt += jam.lost; p.cur.jammed = true; } else p.blockedUntil = t + jam.lost;
        this.emit('jam', { lost: jam.lost });
      }
      if (p.cur && t >= p.endAt) {
        const j = this.jobs[p.cur.job]; if (j) j.printEnd = t;
        p.done.push(p.cur.job); this.emit('printEnd', { job: p.cur.job }); p.cur = null;
      }
      if (!p.cur && t >= p.blockedUntil && p.queue.length) {
        const ok = p.queue.filter((q) => !this.printAfter[q.job] || p.done.includes(this.printAfter[q.job]) || this.jobs[this.printAfter[q.job]].state === 'skip');
        if (!ok.length) return;
        const rank = (q) => { const i = this.printOrder.indexOf(q.job); return i < 0 ? -1 : i; };
        ok.sort((a, b) => rank(a) - rank(b) || a.ready - b.ready);
        const q = ok[0]; p.queue.splice(p.queue.indexOf(q), 1);
        const change = q.forms !== p.forms ? FORMS_CHANGE : 0;
        p.forms = q.forms; p.cur = q; p.endAt = t + change + q.min;
        const j = this.jobs[q.job]; if (j) j.printStart = t + change;
        this.emit('printStart', { job: q.job, change });
      }
    }

    // Add a one-off job during the night (event deck: a programmer's test job, a rerun).
    addJob(spec) {
      const j = Object.assign({ needs: [], cond: [], ext: [], drives: 0, printMin: 0, forms: 'plain', restart: 'Rerun from top OK', order: 999 }, spec);
      j.state = 'wait'; j.pri = spec.pri != null ? spec.pri : 50; j.dur = j.remain = spec.avg; j.notBefore = this.t; j.abends = 0;
      this.jobs[j.name] = j;
    }
    // Stretch a running or waiting job (event deck: a long runner, a slow mount).
    stretch(name, min) { const j = this.jobs[name]; if (!j) return; if (j.state === 'run') j.endAt += min; else j.remain += min; }

    allDone() {
      const jobsDone = Object.values(this.jobs).every((j) => j.state === 'done' || j.state === 'skip');
      return jobsDone && !this.printer.cur && this.printer.queue.length === 0;
    }

    run(limit) { limit = limit || 900; while (this.t < limit && !this.allDone()) this.step(); return this.results(); }

    finishTime(d) {
      const j = this.jobs[d.job]; if (!j || j.state === 'skip') return null;
      return d.kind === 'print' ? j.printEnd : j.end;
    }

    results() {
      const deadlines = (this.sc.deadlines || []).map((d) => {
        const at = clock(d.at), fin = this.finishTime(d);
        return { name: d.name, job: d.job, kind: d.kind || 'end', at, finish: fin, margin: fin == null ? null : at - fin };
      });
      return { t: this.t, deadlines, jobs: this.jobs, doublePosted: this.doublePosted, log: this.log };
    }
  }

  const api = { parseCSV, buildJobs, clock, fmt, fmtMargin, parseArrival, Sim, rngFrom };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.BatchSim = api;
})(typeof window !== 'undefined' ? window : globalThis);
