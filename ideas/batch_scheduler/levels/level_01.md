# Level 1, Night 1: the bank's Monday night (Claude draft 2026-12-05, for Wayne to correct)

Everything here is a DRAFT. Numbers are placeholders until a simulator checks them, the same
way the truck game's Night 1 was tuned. The job list is in data/night_01_jobs.csv (open in Excel).
Updated 2026-12-05 after research (research_2026-12-05_bank_batch.md): check processing added
(CHK010/CHK020), online balance file rebuild (DDA090), overdraft list for officers, 11 PM shift change.
27 jobs.

## The setting
- Ashford County Bank (fictional), 1983. One CPU. Names: see screens/night_01_screens.md.
- Night 1 = Monday night: posts Monday's business. Not month end.
- The player is the operator trainee. Trainer Doris M. is on shift.

## Resources
| Resource | Night 1 | Notes |
|---|---|---|
| Initiators, class A (disk jobs) | 3 | |
| Initiators, class T (tape jobs) | 2 | |
| Tape drives | 4 | Reel tapes; each mount takes an operator 1-3 min |
| Printer | 1 line printer | Forms change (plain / statement forms / notice forms) takes ~10 min |
| Operators | 2 per shift | 2nd shift 3 PM-11 PM, 3rd shift 11 PM-7 AM: a handoff in the middle of the batch (names TBD) |
| On call | Deposits programmer, ACH/loans programmer, systems programmer | Characters TBD |

## Batch window and deadlines
- Onlines (CICS) come down at 7:00 PM; batch can start on anything that needs the files closed.
- The inbound ACH tape from the Fed arrives about 9:00 PM (8:30-10:00 PM on Night 1), by the Fed's courier.
- Transit releases the day's check capture tapes once the day's work is proofed and balanced to
  the penny: about 9:30 PM (8:30-11:00 PM). Posting can't start without BOTH.

| Deadline | Time | What has to be done |
|---|---|---|
| Outbound ACH tape on the Fed courier | 1:30 AM | ACH040 |
| ATM balance file sent | 5:30 AM | ATM020 |
| Branch reports printed and bursted for the courier | 5:00 AM (courier 5:30) | DDA060 + its printing |
| Onlines back up | 6:00 AM | DDA080 backup done, HK020 reorg done if it ran, CICSUP |
| Trial balance to Accounting | 7:00 AM | GL030 + its printing |
| Overdraft list on the officers' desks (pay/return decisions) | 8:00 AM | DDA050 + its printing |
| Statements and notices to the mail room | 8:00 AM (soft) | DDA070, LN020 + printing |

## The job network (who feeds whom)
```
ONLINES DOWN 7:00P
 |-- BKP010 backup ---------------------------------+
 |-- DDA010 extract -- DDA015 edit --+-- ACH030 -- ACH040 outbound tape  (Fed courier 1:30A)
 |                                   |-- LN010 loans -- LN020 notices
 |                                   +--------+
 |                                            v
 TRANSIT ~9:30P -- CHK010 -- CHK020 --+
 ACH TAPE ~9:00P -- ACH010 -- ACH020 --+--> DDA020 sort -- DDA030 POST <--+ (needs BKP010)
                                                          |
             ATM010 -- ATM020 (ATM network 5:30A) <-------+
             DDA050 overdraft list (officers 8:00A) <-----+
                                                          v
                                                   DDA040 interest
                          +-------------------------------+-----------------+
                          v                               v                 v
                DDA060 branch reports           DDA070 statements     GL010 -- GL020 -- GL030 (7:00A)
                (courier 5:30A)                                        (also needs LN010, ACH020)
                                   DDA080 backup + DDA090 online balance rebuild (after DDA040 + LN010)
                                     |-- HK010 purge (deferrable)
                                     |-- HK020 reorg (deferrable, before 6:00A)
                                     v
                                  CICSUP onlines up 6:00A
 HK030 weekly dump: any time, 2 tape drives, must run one night Mon-Fri
```

## How an average Night 1 goes (average times, hand-checked)
- DDA posting can't start until Transit's check tapes AND the ACH tape are read and sorted: with
  Transit at 9:30 PM, DDA030 runs about 10:30 PM to midnight. That's the critical path.
- The operators change shifts at 11:00 PM, usually in the middle of posting.
- Average night: everything done by about 2:30 AM, printing done about 3:45 AM. Plenty of slack
  on purpose: the trainee's first night.
- What can go wrong on Night 1 (the trainer warns about some of it):
  - Transit is late (11:00 PM) and DDA030 runs long (2:15): posting ends about 2:00 AM.
  - Printer order then matters: printing 90 minutes of statements before the branch reports
    can make the branch reports miss the 5:00 AM courier.
  - Running the weekly dump (2 drives, 1:30) at the wrong time ties up both tape initiators.
  - Abends (Night 1 has at most one, scripted or random TBD) eat the slack.

## The trainee's light scheduling choices on Night 1 (Claude suggestion)
1. **Printer order**: which reports print first (branch reports vs statements vs notices), and
   when to change forms.
2. **Housekeeping**: run the REORG and the weekly dump tonight, or a later night this week.
3. **Tape staging**: tell the tape operator which tapes to pull ahead of time.

## What the trainer handles in the background on Night 1 (Claude suggestion)
- Priorities and initiator classes, hold times, change control, late Transit / late ACH tape decisions.
- The trainer explains a few of them as they happen, so the player learns them before they
  become the player's job.

## Open questions for Wayne (one at a time)
1. Is the job list realistic for a 1983 bank night? Anything missing or wrong (names, order,
   run times)?
2. ANSWERED by research: ACH came on tape through the Fed's courier network until the Fed required
   electronic connections in 1993.
3. DECIDED (Wayne, 2026-12-05): realism isn't the test; we choose whatever makes the game more
   challenging and fun. So Night 1 has ONE printer (print order is a real choice). A second printer
   can come later as an upgrade the player earns or buys (Claude suggestion).
4. DECIDED (Wayne, 2026-12-05): one scripted abend with Doris walking the player through it
   (DDA020 SB37 at 10:24 PM; see screens/night_01_screens.md).
5. Job naming: these follow a simple stream + number pattern (DDA030). Real shops often used
   8-character names with a system prefix (e.g. a bank code). Want something more authentic?
