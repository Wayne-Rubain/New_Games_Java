# Research: how a bank's night batch really ran, 1970s-1980s (2026-12-05)

Claude's deep dive at Wayne's request ("I've never supported a bank's batch processing").
Goal: check the Night 1 job list (levels/level_01.md, data/night_01_jobs.csv) against real
practice. Findings first, then what changed in the draft. Nothing here is decided.

## What the sources say

### 1. Checks were the heart of the night (the big thing the first draft missed)
- During the day the bank's Proof and Transit departments ran checks and deposits through
  MICR reader/sorters. The MICR data was written to tape, and "Those tapes were sent to the
  fourth floor IBM computer room to be used as input to the nightly checking account
  applications." Unreadable items went to keypunch; the cards fed the same nightly run.
  (Memoir of a First National Bank of Atlanta transit operator, 1968-1980s.)
- **Posting could not start until the whole day's work was proofed and balanced "to the
  penny"** and Transit sent its final totals and approval. Runs were "rarely" in balance on
  the first try (misreads, jams, piggybacked checks, wrong batch totals). Later the rule was
  relaxed: posting could go ahead slightly out of balance, fixed the next day. (Same memoir.)
- Proof often ran "until very late at night" as couriers arrived at staggered times; big city
  banks ran proof around the clock. (CUSO Magazine history; OCC Comptroller's Handbook.)
- Volume: the Atlanta bank (big) handled about a million checks a day in 1968. A mid-size bank
  in 1983 would be far fewer (Claude's guess: 100,000-300,000 items a day).
- The Fed's cash-letter deadlines were strict: "A minute late was the same as a day late or in
  the case of Fridays, three days late." (Memoir.) That's Transit's deadline, not the batch's,
  but it explains why Transit was often late handing its tapes to the computer room.
- Shifts at the remote centers: 2nd shift 3 PM-11 PM, 3rd shift 11 PM-7 AM (one person on 3rd).
  Reports were "rarely done before midnight." (Memoir.)

### 2. ACH really did come on tape, through the Fed's courier network
- ACH files reached the Fed "primarily [on] magnetic tapes and later floppy disks," delivered
  "along with other deliveries such as paper checks or currency," using the Fed's
  check-transport network of planes and trucks. (Federal Reserve History essay; The Fed
  Explained.)
- The Fed added a second "night" processing cycle in 1979. Until **1993**, when the Fed required
  electronic connections, some ACH items had to be originated up to two days before settlement.
- Main ACH uses: payroll direct deposit, consumer bill payments, Social Security.
- Game use: Night 1 (1983) is right to have an inbound ACH TAPE and an outbound ACH TAPE for the
  courier. The 1993 switch to transmission is a natural career-timeline event.

### 3. Memo posting by day, hard posting at night
- Online systems "memo posted" during the day (a provisional balance). The nightly batch did
  the real ("hard") posting, then rebuilt the online files; memo systems "often need to go
  off-line while the database is re-loaded to prepare for the next day's business."
  (Memo posting definitions; Wikipedia.)
- Game use: add a job that **rebuilds the online balance file** after posting, which the
  onlines need before they come up at 6:00 AM.

### 4. ATMs ran on a "positive balance file" while the bank was in batch
- The ATM switch kept a positive balance file and authorized withdrawals from it ("stand-in")
  when the bank's host was offline; the file was refreshed from the host, usually nightly.
  (Fiserv, CSFi and BASE24 documentation; modern, but the same mechanism.)
- Game use: ATM010/020 are right. A late ATM file means ATMs approve against yesterday's
  balances all morning (overdraft risk), which makes the 5:30 AM deadline meaningful.

### 5. The overdraft list was for officers, not just the mail
- Whether there's enough money is decided in nightly processing; the bank then decides to pay
  or return the item. (Chase, Huntington, PNC overdraft pages.) Returns run against the
  "midnight deadline": midnight of the banking day after the check arrived. (Law review
  article; 1986 court case.)
- Game use: the overdraft (pay/return) list has to be on the officers' desks in the morning so
  they can decide before the return deadline. A harder deadline than "mail room 8:00 AM."

### 6. Branch reports: paper and microfiche
- Bank data centers were early users of computer output microfilm (COM) for daily balance
  lists; branches read reports on microfiche, and one bank made about 11,000 original and 37,000
  copy fiche a month. (Computerwoche; American Banker.) The trial balance was printed on
  multi-part forms and decollated (split) before it went out. (Memoir.)
- Game use: Night 1 keeps printed branch reports (simpler). A COM tape for the microfilm
  service is a good later-level addition (another tape, another courier deadline).

### 7. Equipment flavor (memoir)
- IBM 1403 printer at 600 lines a minute (1971); carriage control tapes, multi-part forms,
  decollators, bursters. Reader/sorters 1,600-2,000 documents a minute, 13+ pockets.
- Leased data lines with 4800-baud modems "spotty at best."

## Changes made to the Night 1 draft (Claude, 2026-12-05)
1. **Added check processing:** CHK010 reads the day's capture tapes from Transit (held until
   Transit releases its balanced totals, about 9:30 PM, range 8:30-11:00 PM); CHK020 merges the
   keypunched reject cards and balances to Transit's totals. DDA020 now needs CHK020 as well as
   ACH020, so posting waits for BOTH Transit and the Fed's ACH tape.
2. **Added DDA090:** rebuild the online (memo) balance file after posting; CICSUP needs it.
3. **Changed DDA050:** now the overdraft list for officers' pay/return decisions, due 8:00 AM
   (printed), plus NSF notices.
4. **Shift change at 11:00 PM** noted (2nd to 3rd shift operators; flavor and a handoff moment).
5. Kept: inbound/outbound ACH tapes, ATM balance file, printed branch reports, one printer.

## Ideas for later levels (not decided)
- [idea] "Post out of balance?" decision: Transit is still $1,212.40 out at 11:30 PM. Wait, or
  post now and let Transit fix it tomorrow (real practice, per the memoir). A good level 3+ choice.
- [idea] Friday nights: Transit's Fed deadlines cost three days of float if missed, so Transit
  is later and more stressed; posting starts later.
- [idea] COM microfiche tape for branch reports, picked up by the microfilm service.
- [idea] 1993: ACH moves from tape to transmission (career timeline event).
- [idea] Inclearings from the Fed (checks drawn on our bank) arrive overnight and add volume.

## Sources
- Bank transit/computer memoir (First National Bank of Atlanta and its remote centers, 1968-1980s):
  https://billyjim47.blogspot.com/2013/05/my-life-with-technology-chapter-13.html ,
  https://billyjim47.blogspot.com/2013/05/my-life-with-technology-chapter-20.html ,
  https://billyjim47.blogspot.com/2013/05/my-life-with-technology-chapter-21.html
- Federal Reserve History, Automated Clearing House Payments: https://www.federalreservehistory.org/essays/automated-clearing-house
- The Fed Explained: https://www.federalreserve.gov/aboutthefed/files/the-fed-explained.pdf
- The History of Check Processing (CUSO Magazine): https://cusomag.com/2022/03/30/the-history-of-check-processing/
- OCC Comptroller's Handbook, Cash Accounts: https://www.occ.gov/publications-and-resources/publications/comptrollers-handbook/files/cash-accounts/pub-ch-cash-accounts.pdf
- Memo posting: https://en.wikipedia.org/wiki/Memo_posting
- Positive balance file / stand-in: https://www.portico.fiservapps.com/PEZ-Zone/Help/PorticoHelp/Authorizing_ATM_Transactions.htm , https://www.csfi.com/index.php/ezswitch-2/
- Nightly posting decides pay/return: https://www.chase.com/personal/checking/overdraft-services/how-transactions-post
- Midnight deadline: https://academiccommons.columbia.edu/doi/10.7916/D87H1W66/download
- COM at banks: https://www.computerwoche.de/article/2852560/mikrofilm-soll-kunden-halten.html , https://www.americanbanker.com/news/first-michigan-is-using-laser-discs-to-store-document-images
