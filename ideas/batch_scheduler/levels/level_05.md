# Level 1, Night 5: Friday, the first night without Doris (Claude draft 2026-12-06)

Claude's decisions (Wayne: full permission). Numbers are placeholders until a simulator checks them.
Job list: data/night_05_jobs.csv. Mock-ups: canvas page "Night 5 screens".
Night 5 ends Level 1 (week 1). The week report decides the promotion from trainee to operator.

## What Night 5 teaches
1. **Deadlines change with the day.** Friday night feeds a Saturday: the mail room is closed until
   Monday, the officers' overdraft list is due 9:00 AM (Saturday duty officer), the branches open
   9 to noon. The player has to read the Friday deadline sheet, not assume Monday's.
2. **Post out of balance, with approval.** Friday is Transit's worst night. At 11:30 PM they're
   still $1,212.40 out. Waiting costs the branch reports their courier; posting now is allowed,
   but only with the night manager's OK.
3. **The weekly jobs come due.** Anything weekly still owed (the pack dump, the purge) MUST run
   tonight. Plus a new weekly report.
4. **Solo after 11 PM.** Doris leaves with the 2nd shift. After 11, a hint means phoning her at home.

## What changes from Night 4
| | Night 4 | Night 5 |
|---|---|---|
| Night | Thursday, March 10, 1983 | Friday, March 11, 1983 |
| Doris | On shift, hints 1 point | **Leaves at 11 PM.** Before: hints 1 point. After: call her at home, 2 points, 3 calls max |
| Transit | ~9:30 PM | **Late: Friday.** Wanda calls ~11:30 PM, still out of balance (see below) |
| Fed ACH tape | ~9:00 PM | ~9:00 PM (Friday file is bigger: ACH020 runs 35 min) |
| Tape drives | 3 until 3 AM | 4 (fixed) |
| Deposits on-call | Phil R. | Phil R. (Walt H. back Monday) |
| Weekly jobs | owed | **Due tonight:** PHKPW030 pack dump and PHKPW010 purge if still owed; new **PDDAW100** weekly branch summary |
| Deadlines | weekday | **Friday sheet** (below) |
| Statements | Thursday cycle | Friday cycle: run 55, print 80 |

## The Friday deadline sheet
| Deadline | Weekday | Friday night |
|---|---|---|
| Outbound ACH on the Fed courier | 1:30 AM | 1:30 AM (same) |
| ATM balance file | 5:30 AM | 5:30 AM (same: Saturday is a big ATM day) |
| Branch reports to the courier | 5:00 AM | **5:00 AM** (same: branches open Saturday 9-12) |
| Onlines up | 6:00 AM | **7:00 AM** (Saturday) |
| Trial balance to Accounting | 7:00 AM | **Monday 7:00 AM** (Accounting is closed) |
| Overdraft list to the officers | 8:00 AM | **9:00 AM** (Saturday duty officer) |
| Statements and notices to the mail room | 8:00 AM | **Monday 8:00 AM** |
| Weekly branch summary (new) | - | **Monday 8:00 AM** |

The trap: a player who prints statements before the branch reports "because the mail room is
8 AM" is printing for a mail room that won't open for 2 days.

## Out of balance at 11:30 PM
- Friday: weekend deposits, payroll checks, the Fed's Friday cash-letter deadlines (a missed Friday
  cash letter costs the bank three days of float), so Transit runs late every Friday.
- 11:30 PM, Wanda J. calls: "We're out $1,212.40 and I can't find it. Could be another 45 minutes.
  You want it now, out of balance?"
- Bank policy (run book, Transit page): "Posting may start out of balance up to $5,000 with the
  night manager's approval. Transit corrects the difference next business day."
- Night manager: **Hal M.** (home phone on the roster; answers in ~5 min; grumbles, approves if
  the amount is under the limit and you can say why: "branch reports courier").
- Choices:
  1. **Call Hal, get approval, release now.** Posting starts ~12:10 AM. Branch reports printed
     ~4:20 AM, 40 min margin. Good call.
  2. **Release now without calling Hal.** Same timing, but Procedures -3 and a Monday memo.
  3. **Wait for Transit to balance (~12:15 AM).** Posting starts ~12:55 AM; branch reports would
     print ~5:05 AM, **5 minutes late**, unless the player prints the branch reports before the
     overdraft list (the overdraft list isn't due until 9:00 tonight). That reorder saves ~30 min
     and makes the courier. The deadline sheet is the clue.
- Monday's In box (Level 2 opener): "Transit found the $1,212.40: a check encoded $1,512.40 instead
  of $300.00. Fixed."

## Doris leaves at 11
- On the shift change screen she hands the player her Friday note: "You'll be fine, hon. Read the
  Friday sheet. Call Hal before you post out of balance. Don't call me unless something's on fire."
- After 11, the Ask Doris button reads "CALL DORIS AT HOME (-2)". Three calls max. She's sleepy
  and her hints are shorter.

## Average Night 5 with good play (hand-checked)
| Time | What |
|---|---|
| 7:00-7:55 PM | PDDAD005 backup, PDDAD010/015, PLNSD010/020, PACHD030/040 |
| 8:00-9:30 PM | PHKPW030 pack dump (if owed), 2 drives |
| 9:00-9:45 PM | Fed tape: PACHD010, PACHD020 (35 min Friday) |
| 11:00 PM | Shift change, Doris goes home |
| 11:30 PM | Wanda's call; call Hal (5 min), approval |
| 11:35 PM-12:10 AM | PCHKD010, PCHKD020 |
| 12:10-12:50 AM | PDDAD020 sort |
| 12:50-2:20 AM | PDDAD030 posting |
| 2:20-2:50 AM | PDDAD040, PATMD010/020, PDDAD050 |
| 2:50-3:15 AM | PDDAD060 branch reports |
| 3:20-4:20 AM | Branch reports print |
| 2:50-3:40 AM | PDDAD080 backup, PDDAD090 |
| 3:40-4:05 AM | PHKPW010 purge (if owed) |
| 4:05-5:20 AM | PHKPD020 reorg |
| 4:20 AM on | Overdraft list, trial balance, statements, weekly summary print |
| 7:00 AM | Onlines up (Saturday) |

Margins with good play: Fed courier +5:35, ATMs ~+2:40, branch reports ~+0:40, onlines ~+1:40,
overdraft list ~+3:50, Monday items: plenty.

## New job
- **PDDAW100** weekly branch summary: A, 20 min, needs PDDAD040, prints 30 min on plain paper,
  due Monday 8:00 AM. Can wait for Saturday day shift if the printer is busy.

## Week 1 report and the promotion
After the Friday morning report comes the **week report**:
- Each night's grade, and the week total.
- A skills checklist, one line per lesson, checked if the player did it right at least once:
  read the run book before paging; fixed a safe abend; paged the right person; restarted at the
  step; used waiting time; set a hold with a cutoff; backed out a changed job; handled the supply
  shortage; read the Friday deadline sheet; posted out of balance with approval.
- **Promotion:** week average B- or better and no "posted the day twice" = promoted to
  **Operator** (Level 2 starts Monday, March 14, 1983). Otherwise: "Another week as trainee"
  (Level 1 replays with different random draws), which no player is ever stuck in more than twice:
  after two tries, promotion is automatic with Doris's note "Some of us learn slow, hon. I did."
- Doris's letter for the personnel file, one paragraph, built from what the player did well and
  badly.

## Screens for Night 5
Reused: everything from Nights 1-4.
New (mock-ups on the canvas, page "Night 5 screens"):
1. **Friday deadline sheet**: weekday vs Friday, the changed ones stamped.
2. **Out of balance**: Wanda's call, the policy, Hal's approval, the three choices with timing.
3. **Week 1 report and promotion**: five nights, the skills checklist, Doris's letter, PROMOTED.

## Claude decisions Wayne can change
- Night manager Hal M. (new character, approves out-of-balance posting).
- Promotion rule: week average B- or better, no double posting; automatic after two tries.
- Saturday onlines at 7:00 AM; branches open 9-12.
