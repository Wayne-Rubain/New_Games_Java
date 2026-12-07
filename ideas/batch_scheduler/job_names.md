# Job names (decided 2026-12-06: Wayne "go ahead, rename them all")

Authentic 8-character names with a system prefix, always shown with a plain-English description
beside them. On chart bars too short for the full name, the short form (DDA030) is shown instead,
or nothing (the legend explains the color). No setting to switch between long and short names.

## The pattern
```
P  DDA  D  030
|   |   |   +-- sequence in the stream (steps of 5 or 10, room to add jobs)
|   |   +------ frequency: D daily, W weekly, M month-end, Q quarter-end, Y year-end
|   +---------- application: DDA deposits, CHK checks, ACH, ATM, LNS loans, GLD general ledger,
|               HKP housekeeping (later: CRD cards, SAV savings, CDS certificates, TRS trust...)
+-------------- P production (T test, later in the career)
```
- Never use a real bank's code or a real product's name in a prefix.
- CICSUP (bringing the onlines up) is an operator action, not a batch job, so it keeps its name.

## Old name to new name
| Old | New | What it does |
|---|---|---|
| BKP010 | PDDAD005 | Back up the DDA master before posting (now part of the Deposits stream) |
| DDA010 | PDDAD010 | Pull the day's teller and online transactions |
| DDA015 | PDDAD015 | Edit and balance transactions |
| DDA020 | PDDAD020 | Sort checks, deposits and ACH by account |
| DDA030 | PDDAD030 | Post the day |
| DDA040 | PDDAD040 | Accrue interest |
| DDA050 | PDDAD050 | Overdraft list for officers + NSF notices |
| DDA060 | PDDAD060 | Branch reports |
| DDA070 | PDDAD070 | Statement cycle |
| DDA080 | PDDAD080 | Back up the DDA master after posting |
| DDA090 | PDDAD090 | Rebuild the online (memo) balance file |
| CHK010 | PCHKD010 | Read the check capture tapes from Transit |
| CHK020 | PCHKD020 | Merge reject cards, balance to Transit |
| ACH010 | PACHD010 | Read the Fed's inbound ACH tape |
| ACH020 | PACHD020 | Edit and sort inbound ACH |
| ACH025 | PACHD025 | Read the Ashford Mills payroll tape (Wednesdays) |
| ACH030 | PACHD030 | Build outbound ACH |
| ACH040 | PACHD040 | Write the outbound ACH tape |
| ATM010 | PATMD010 | Build the ATM balance file |
| ATM020 | PATMD020 | Send it to the ATM network |
| LN010 | PLNSD010 | Post loan payments |
| LN020 | PLNSD020 | Past-due notices |
| GL010 | PGLDD010 | Collect GL entries |
| GL020 | PGLDD020 | Post the general ledger |
| GL030 | PGLDD030 | Trial balance |
| HK010 | PHKPW010 | Purge closed-account history (weekly, any night) |
| HK020 | PHKPD020 | Reorganize the DDA master (nightly, deferrable) |
| HK030 | PHKPW030 | Weekly full-volume pack dump |

## Not renamed
- research_*.md files keep the old names (they record what was written at the time).
- The "Looks" page of the design canvas (style samples A, B, C and the two consoles) keeps its
  old 1987 sample names; it compares styles, not jobs.
