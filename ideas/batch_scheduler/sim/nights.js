// Scenarios for Level 1, Nights 1-5 (Claude, 2026-12-12), taken from levels/level_0N.md.
// "expect" = the hand-checked numbers written in the level files, so the checker can compare.
// Each night has a "good" plan plus the bad plays the level file makes claims about.
(function (root) {
  'use strict';

  const WEEKDAY = [
    { name: 'Outbound ACH on the Fed courier', job: 'PACHD040', kind: 'end', at: '1:30A' },
    { name: 'ATM balance file', job: 'PATMD020', kind: 'end', at: '5:30A' },
    { name: 'Branch reports printed', job: 'PDDAD060', kind: 'print', at: '5:00A' },
    { name: 'Onlines up', job: 'CICSUP', kind: 'end', at: '6:00A' },
    { name: 'Trial balance to Accounting', job: 'PGLDD030', kind: 'print', at: '7:00A' },
    { name: 'Overdraft list to officers', job: 'PDDAD050', kind: 'print', at: '8:00A' },
    { name: 'Statements to mail room', job: 'PDDAD070', kind: 'print', at: '8:00A' },
    { name: 'Notices to mail room', job: 'PLNSD020', kind: 'print', at: '8:00A' },
  ];
  const FRIDAY = [
    { name: 'Outbound ACH on the Fed courier', job: 'PACHD040', kind: 'end', at: '1:30A' },
    { name: 'ATM balance file', job: 'PATMD020', kind: 'end', at: '5:30A' },
    { name: 'Branch reports printed', job: 'PDDAD060', kind: 'print', at: '5:00A' },
    { name: 'Onlines up (Saturday)', job: 'CICSUP', kind: 'end', at: '7:00A' },
    { name: 'Overdraft list (Saturday officer)', job: 'PDDAD050', kind: 'print', at: '9:00A' },
  ];
  // Doris's print order: by deadline. Short control reports (not listed) print as they come.
  const PRINT = ['PDDAD060', 'PGLDD030', 'PDDAD050', 'PLNSD020', 'PDDAD070', 'PDDAW100'];
  // Doris's priorities: the critical path first.
  const PRI = ['PDDAD005', 'PDDAD010', 'PDDAD015', 'PCHKD010', 'PCHKD020', 'PACHD010', 'PACHD020', 'PDDAD020', 'PDDAD030',
    'PDDAD040', 'PATMD010', 'PATMD020', 'PDDAD060', 'PDDAD050', 'PACHD025', 'PACHD030', 'PACHD040', 'PDDAD090', 'PDDAD080'];

  const nights = [
    {
      id: 'N1', csv: 'night_01_jobs.csv', title: 'Night 1 Monday: SB37 on the sort',
      plans: [{
        id: 'good', label: 'Good play: SB37 fixed per run book (BIG space, rerun at 10:29), dump deferred, reorg tonight',
        sc: {
          arrivals: { TRANSIT: '9:45P', ACHTAPE: '9:00P' }, skip: ['PHKPW030', 'PHKPW010'], priority: PRI, printOrder: PRINT,
          abends: [{ job: 'PDDAD020', atClock: '10:24P', code: 'SB37', fixMin: 5, mode: 'topSafe' }],
          deadlines: WEEKDAY,
        },
        expect: [{ what: 'PDDAD020 sort ends (after SB37 restart)', job: 'PDDAD020', field: 'end', at: '11:08P' },
          { what: 'PDDAD030 posting starts after 11 PM shift change', job: 'PDDAD030', field: 'start', at: '11:08P' }],
      }],
    },
    {
      id: 'N2', csv: 'night_02_jobs.csv', title: 'Night 2 Tuesday: fog, S0C7 in posting',
      plans: [{
        id: 'good', label: 'Good play: dump during the ACH wait (9:00P), page Walt, restart at POST2',
        sc: {
          arrivals: { TRANSIT: '9:20P', ACHTAPE: '10:45P' }, skip: ['PHKPW010'], notBefore: { PHKPW030: '9:00P' }, priority: PRI, printOrder: PRINT,
          abends: [{ job: 'PDDAD030', atFrac: 0.45, code: 'S0C7', step: 'POST2', fixMin: 35, mode: 'step', remainMin: 55 }],
          deadlines: WEEKDAY,
        },
        expect: [{ what: 'Posting ends', job: 'PDDAD030', field: 'end', at: '2:10A' },
          { what: 'ACH courier margin', deadline: 'Outbound ACH on the Fed courier', margin: '+5:35' },
          { what: 'ATM margin', deadline: 'ATM balance file', margin: '+2:40' },
          { what: 'Branch reports margin', deadline: 'Branch reports printed', margin: '+0:55' },
          { what: 'Onlines margin', deadline: 'Onlines up', margin: '+1:15' },
          { what: 'Trial balance margin', deadline: 'Trial balance to Accounting', margin: '+3:30' },
          { what: 'Statements margin', deadline: 'Statements to mail room', margin: '+2:00' }],
      }, {
        id: 'dump-late', label: 'Bad play: no dump during the wait (it runs after posting, at 2:00A)',
        sc: {
          arrivals: { TRANSIT: '9:20P', ACHTAPE: '10:45P' }, skip: ['PHKPW010'], notBefore: { PHKPW030: '2:00A' }, priority: PRI, printOrder: PRINT,
          abends: [{ job: 'PDDAD030', atFrac: 0.45, code: 'S0C7', fixMin: 35, mode: 'step', remainMin: 55 }],
          deadlines: WEEKDAY,
        },
        expect: [{ what: 'Level file says: onlines come up late', deadline: 'Onlines up', claim: 'late' }],
      }],
    },
    {
      id: 'N3', csv: 'night_03_jobs.csv', title: 'Night 3 Wednesday: payroll hold, printer jam',
      plans: [{
        id: 'good', label: 'Good play: hold PACHD030 for the payroll tape, cutoff 12:45A; tape 11:30P; jam 1:40A',
        sc: {
          arrivals: { TRANSIT: '9:25P', ACHTAPE: '9:00P', PAYROLL: '11:30P' }, skip: ['PHKPW030', 'PHKPW010'], priority: PRI, printOrder: PRINT,
          holds: { PACHD030: { untilJob: 'PACHD025', cutoff: '12:45A' } }, jams: [{ at: '1:40A', lost: 20 }],
          deadlines: WEEKDAY,
        },
        expect: [{ what: 'Posting ends', job: 'PDDAD030', field: 'end', at: '12:10A' },
          { what: 'ACH courier margin', deadline: 'Outbound ACH on the Fed courier', margin: '+1:20' },
          { what: 'ATM margin', deadline: 'ATM balance file', margin: '+4:50' },
          { what: 'Branch reports margin', deadline: 'Branch reports printed', margin: '+2:35' },
          { what: 'Onlines margin', deadline: 'Onlines up', margin: '+3:10' },
          { what: 'Trial balance margin', deadline: 'Trial balance to Accounting', margin: '+4:00' },
          { what: 'Statements margin', deadline: 'Statements to mail room', margin: '+3:00' }],
      }, {
        id: 'late-tape-cutoff', label: 'Tape very late (1:10A): cutoff releases at 12:45A',
        sc: {
          arrivals: { TRANSIT: '9:25P', ACHTAPE: '9:00P', PAYROLL: '1:10A' }, fixed: ['PAYROLL'], skip: ['PHKPW030', 'PHKPW010'], priority: PRI, printOrder: PRINT,
          holds: { PACHD030: { untilJob: 'PACHD025', cutoff: '12:45A' } }, jams: [{ at: '1:40A', lost: 20 }],
          deadlines: WEEKDAY,
        },
        expect: [{ what: 'Level file says: released at 12:45A, done ~1:20A (+0:10)', deadline: 'Outbound ACH on the Fed courier', margin: '+0:10' }],
      }, {
        id: 'late-tape-cutoff-ach-first', label: 'Tape very late (1:10A): cutoff releases at 12:45A AND the player puts the ACH jobs first',
        sc: {
          arrivals: { TRANSIT: '9:25P', ACHTAPE: '9:00P', PAYROLL: '1:10A' }, fixed: ['PAYROLL'], skip: ['PHKPW030', 'PHKPW010'], priority: ['PACHD025', 'PACHD030', 'PACHD040'].concat(PRI), printOrder: PRINT,
          holds: { PACHD030: { untilJob: 'PACHD025', cutoff: '12:45A' } }, jams: [{ at: '1:40A', lost: 20 }],
          deadlines: WEEKDAY,
        },
        expect: [{ what: 'Level file says: released at 12:45A, done ~1:20A (+0:10)', deadline: 'Outbound ACH on the Fed courier', margin: '+0:10' }],
      }, {
        id: 'late-tape-nocutoff', label: 'Bad play: hold with no cutoff, tape 1:10A',
        sc: {
          arrivals: { TRANSIT: '9:25P', ACHTAPE: '9:00P', PAYROLL: '1:10A' }, fixed: ['PAYROLL'], skip: ['PHKPW030', 'PHKPW010'], priority: PRI, printOrder: PRINT,
          holds: { PACHD030: { untilJob: 'PACHD025' } }, jams: [{ at: '1:40A', lost: 20 }],
          deadlines: WEEKDAY,
        },
        expect: [{ what: 'Level file says: outbound misses the 1:30A courier', deadline: 'Outbound ACH on the Fed courier', claim: 'late' }],
      }],
    },
    {
      id: 'N4', csv: 'night_04_jobs.csv', title: 'Night 4 Thursday: changed job abends, drive 3 down',
      plans: [{
        id: 'good', label: 'Good play: dump done earlier in week, drive 3 down 8P-3A, S0C4 backed out and rerun',
        sc: {
          arrivals: { TRANSIT: '9:30P', ACHTAPE: '9:00P' }, skip: ['PHKPW030', 'PHKPW010'], priority: PRI, printOrder: PRINT,
          drives: [{ at: 0, cap: 4 }, { at: '8:00P', cap: 3 }, { at: '3:00A', cap: 4 }],
          abends: [{ job: 'PDDAD060', atFrac: 1.0, code: 'S0C4', fixMin: 5, mode: 'topSafe' }],
          deadlines: WEEKDAY,
        },
        expect: [{ what: 'Posting ends', job: 'PDDAD030', field: 'end', at: '12:15A' },
          { what: 'PDDAD060 rerun ends', job: 'PDDAD060', field: 'end', at: '1:40A' },
          { what: 'ACH courier margin', deadline: 'Outbound ACH on the Fed courier', margin: '+5:35' },
          { what: 'ATM margin', deadline: 'ATM balance file', margin: '+4:45' },
          { what: 'Branch reports margin', deadline: 'Branch reports printed', margin: '+2:15' },
          { what: 'Onlines margin', deadline: 'Onlines up', margin: '+2:40' },
          { what: 'Trial balance margin', deadline: 'Trial balance to Accounting', margin: '+3:50' },
          { what: 'Statements margin', deadline: 'Statements to mail room', margin: '+2:30' }],
      }, {
        id: 'dump-owed', label: 'Dump still owed: runs 7:55P-9:25P on 2 of 3 drives',
        sc: {
          arrivals: { TRANSIT: '9:30P', ACHTAPE: '9:00P' }, skip: ['PHKPW010'], notBefore: { PHKPW030: '7:55P' }, priority: PRI, printOrder: PRINT,
          drives: [{ at: 0, cap: 4 }, { at: '8:00P', cap: 3 }, { at: '3:00A', cap: 4 }],
          abends: [{ job: 'PDDAD060', atFrac: 1.0, code: 'S0C4', fixMin: 5, mode: 'topSafe' }],
          deadlines: WEEKDAY,
        },
        expect: [{ what: 'Level file says: dump ends ~9:25P, Fed tape still fits', job: 'PHKPW030', field: 'end', at: '9:25P' }],
      }],
    },
    {
      id: 'N5', csv: 'night_05_jobs.csv', title: 'Night 5 Friday: out of balance, solo after 11',
      plans: [{
        id: 'good', label: 'Good play: call Hal, Transit released 11:35P; dump + purge owed; PDDAW100',
        sc: {
          arrivals: { TRANSIT: '11:35P', ACHTAPE: '9:00P' }, fixed: ['TRANSIT'], notBefore: { PHKPW030: '8:00P' }, priority: PRI, printOrder: PRINT,
          deadlines: FRIDAY,
        },
        expect: [{ what: 'Posting starts', job: 'PDDAD030', field: 'start', at: '12:50A' },
          { what: 'Mock-up N5_02 says posting starts', job: 'PDDAD030', field: 'start', at: '12:10A' },
          { what: 'ACH courier margin', deadline: 'Outbound ACH on the Fed courier', margin: '+5:35' },
          { what: 'ATM margin', deadline: 'ATM balance file', margin: '+2:40' },
          { what: 'Branch reports margin', deadline: 'Branch reports printed', margin: '+0:40' },
          { what: 'Onlines margin', deadline: 'Onlines up (Saturday)', margin: '+1:40' },
          { what: 'Overdraft margin', deadline: 'Overdraft list (Saturday officer)', margin: '+3:50' }],
      }, {
        id: 'wait', label: 'Wait for Transit to balance (12:15A), usual print order',
        sc: {
          arrivals: { TRANSIT: '12:15A', ACHTAPE: '9:00P' }, fixed: ['TRANSIT'], notBefore: { PHKPW030: '8:00P' }, priority: PRI, printOrder: PRINT,
          deadlines: FRIDAY,
        },
        expect: [{ what: 'Level file says: branch reports 5:05A (-0:05)', deadline: 'Branch reports printed', margin: '-0:05' }],
      }, {
        id: 'wait-reorder', label: 'Wait for Transit, print branch reports before the overdraft list',
        sc: {
          arrivals: { TRANSIT: '12:15A', ACHTAPE: '9:00P' }, fixed: ['TRANSIT'], notBefore: { PHKPW030: '8:00P' }, priority: PRI, printOrder: PRINT,
          printAfter: { PDDAD050: 'PDDAD060' }, deadlines: FRIDAY,
        },
        expect: [{ what: 'Level file says: branch reports 4:35A (+0:25)', deadline: 'Branch reports printed', margin: '+0:25' }],
      }],
    },
  ];

  const api = { nights, WEEKDAY, FRIDAY, PRINT, PRI };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.BatchNights = api;
})(typeof window !== 'undefined' ? window : globalThis);
