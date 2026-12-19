# Momentum Backtest: Research Log

One entry per check or decision. Keep it dry: what you expected, what happened, what it means.
This becomes the Data and Method sections of the writeup.

Format:
```
DATE | What was checked or decided
Prediction: (written BEFORE checking)
Result:
Status: PASS / FAIL / OPEN / DECISION
Implication:
```

---

## 9 Dec 2026: Session 1 (spec + data source test)

**9 Dec | Spec v1 written**
Status: DONE. Saved as Spec.docx. Missing sections to add: title/version/date, hypothesis, data, test design, robustness, out of scope, change log.

**9 Dec | Check 1: Historical S&P 500 constituents (Capital IQ)**
Prediction: not written
Result: Index Constituents page shows today's list only (as of 12/09/2026), date cannot be changed. Index Analytics and Screening: no historical membership found. Banner says no access to Constituent Weight data (weights not needed, equal-weight strategy).
Status: FAIL (Capital IQ)
Implication: Need another membership source. Options: CRSP via WRDS (ask SMU library), Wikipedia changes table (free, volunteer-maintained, must be documented as a limitation). Changing source = decision to log once made.

**9 Dec | Check 2: Bankrupt delisted name (Lehman Brothers)**
Prediction: not written
Result: Capital IQ has monthly share price history 1994 to Sept 2008. SPCIQ KEY 473285. Price continues near $0 until Mar 2012 (likely post-bankruptcy OTC trading). Series is "Share Price", i.e. price only. Export and Monthly options available.
Status: PASS
Implication: Capital IQ works for delisted prices. Delisting rule must end at last exchange price / index exit, not the OTC tail. Use SPCIQ KEY as identifier, not ticker.

**9 Dec | Check 3: Acquired name (Bear Stearns or Twitter)**
Moved to Sat 12 Dec.

**9 Dec | Check 4: Total return vs price only**
Prediction: 1.345-1.51 for JNJ, 1.087 for Lehman
Result: Capital IQ Total Return matches theory for JNJ (ratio 1.339 vs predicted band 1.345-1.511). For Lehman, ratio 1.001 vs predicted 1.087. 
Hypothesis: TR is incomplete for delisted names.
Status: PASS for live names, OPEN for delisted.
Action: 16 Dec spot-check of ~15 names.

**Check 5: Ticker reuse ("T", pre/post 2005)**
Moved to Sat 12 Dec.

**9 Dec | DECISION: Membership source**
Decision: Wikipedia S&P 500 changes table = default membership source. Upgrade to CRSP/WRDS if a working WRDS login is confirmed and S&P 500 constituents can be pulled, before building on the membership list.
Reason: Capital IQ historical constituents not accessible (Check 1 FAIL). SMU library lists CRSP 1925 US Stock Database via WRDS (likely has S&P 500 membership, total returns incl. dividends, delisting returns; to confirm once logged in).
Validation planned (Sat 12 Dec): member count at 3-4 dates (~500 each), Lehman in until Sept 2008, ticker to SPCIQ KEY mapping (do Check 5 first).
Open: whether CRSP also replaces Capital IQ for prices. Decide Sat 12 Dec, not before.
Status: DECISION

## 10 Dec 2026

**10 Dec | WRDS account active.** S&P 500 Index Constituents form found (membership start/end dates, INDNO). CRSP SIZ format moved to Legacy; prefer current version.

**10 Dec | DECISION UPDATE: Membership source**
Decision: Membership source = CRSP S&P 500 Index Constituents (WRDS), coverage confirmed through Dec 2025. Replaces Wikipedia default.
Status: Check 1 PASS (via CRSP).
Open for Sat 12 Dec: CRSP vs Capital IQ for prices (if CRSP has monthly total returns + delisting returns, it likely wins; Capital IQ becomes cross-check). Checks 3 and 5 may be unnecessary if CRSP handles prices.

## 12 Dec 2026
Moved to 16th Dec

## 16 Dec 2026: Sessions A + B (12 Dec + 16 Dec slots)

**16 Dec | Membership pull (CRSP S&P 500 Constituents)**
Prediction: one row per stint
Result: one row per stock per trading day (form is daily). 2004-2025 pull:
        2,779,139 rows vs rough estimate ~2.77M. First pull ended 2015 by mistake (1.51M rows); re-pulled.
Status: PASS
Implication: Must collapse to one row per stint (Session B). Raw file kept in data/.

**16 Dec | Check: date range**
Prediction: first trading day Jan 2004 to last trading day Dec 2025
Result: 2004-01-02 to 2025-12-31
Status: PASS

**16 Dec | Check: ~500 members per day**
Prediction: 500 in 2008; slightly over (503-505) in 2016 and 2024 (dual share classes)
Result: 2008-01-02 = 500 (loop and filter give same answer) | 2016-01-04 = 504 | 2024-01-02 = 503
Status: PASS
Implication: Stocks that joined before 2004 are included (e.g. SUNW joined 1992).

**16 Dec | Check: Lehman exit**
Prediction: Sept 2008
Result: mbrenddt = 2008-09-16 (day after bankruptcy filing)
Status: PASS

**16 Dec | OPEN QUESTION: dual share classes**
Some companies have two share classes in the index (e.g. Alphabet GOOGL/GOOG), each with its own PERMNO. One company could enter the top decile twice. Decide on signal day (19 Dec).

**16 Dec | Bugs hit (learning notes)**
- Labels vs values: df.columns is the header row, not the data
- Methods need (): .min without brackets returns the method, not the result
- Text vs date: comparing a Timestamp with text silently gives 0. Write dates as 'YYYY-MM-DD'
- ( ) = do something, [ ] = pick something. df('col') gives a "not callable" error
- Always write dates as 'YYYY-MM-DD' ('01/02/2008' is read month-first by pandas)
- A filter answers exactly the question written: say it in words first ("keep rows where ___ equals ___")
- count() counts all non-empty values; to count matches: filter with df[mask], then .shape[0]
- A line that computes without = or print() is thrown away
- .head(1) returns a labelled mini-column; .iloc[0] returns just the value
- VS Code inline suggestions + Copilot turned off for this project

**16 Dec | Not done (carried to 17 Dec):** CRSP vs Capital IQ prices decision, price pull, collapse to stints, .gitignore, first commit.

---

## Open actions
- [x] Thu 10 Dec: register WRDS account via SMU library page
- [x] Pull CRSP membership + validate (~500 at 3 dates, Lehman exit Sept 2008)
- [ ] 17 Dec block 1: decide CRSP vs Capital IQ for prices; pull monthly returns
- [ ] 17 Dec block 2: collapse membership to stints; write .gitignore (Ava reviews); first commit
- [ ] Add missing sections to spec
- [x] Decide membership source and log it as a DECISION
