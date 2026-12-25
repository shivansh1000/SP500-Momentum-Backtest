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
Closed 19 Dec: not needed. CRSP uses PERMNO (no ticker reuse) and handles delisting returns (flag DE).

**9 Dec | Check 4: Total return vs price only**
Prediction: 1.345-1.51 for JNJ, 1.087 for Lehman
Result: Capital IQ Total Return matches theory for JNJ (ratio 1.339 vs predicted band 1.345-1.511). For Lehman, ratio 1.001 vs predicted 1.087. 
Hypothesis: TR is incomplete for delisted names.
Status: PASS for live names, OPEN for delisted.
Action: 16 Dec spot-check of ~15 names.
Closed 19 Dec: not needed. CRSP uses PERMNO (no ticker reuse) and handles delisting returns (flag DE).

**Check 5: Ticker reuse ("T", pre/post 2005)**
Closed 19 Dec: not needed. CRSP uses PERMNO (no ticker reuse) and handles delisting returns (flag DE).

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
Some companies have two share classes in the index (e.g. Alphabet GOOGL/GOOG), each with its own PERMNO. One company could enter the top decile twice. Decide on signal day (20 Dec).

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

**16 Dec | Not done (carried to 17 Dec):** CRSP vs Capital IQ prices decision, price pull, collapse to stints, .gitignore, first commit. -> done 19 Dec

## 19 Dec 2026: catch-up blocks 1 + 2 (prices + pipeline)

**19 Dec | DECISION: Price source**
Decision: CRSP Monthly Stock File, Annual Update (Stock - Version 2, CIZ). Variable: mthret (total return incl. dividends).
Reason: same PERMNO as membership (no ID mapping); dividends included; delisting returns compounded into mthret (flag DE).
Access notes: Monthly Update and Quarterly Update versions + Legacy (SIZ) = "Not Subscribed" via SMU. Annual Update = subscribed (data through Dec 2025).
Capital IQ = cross-check only.
Status: DECISION

**19 Dec | PERMNO list**
Prediction: ~600 (then revised via Fermi estimate: 500 + 22 yrs x ~22 swaps = ~1,000)
Result: 996 unique PERMNOs. Saved to data/permnos.txt (02_permnos.py).
Status: PASS

**19 Dec | Returns pull + check (04_returns.py)**
Prediction: ~200K rows (996 stocks x 264 months max, fewer since not all existed all 22 yrs)
Result: 190,448 rows | dates 2004-01-30 to 2025-12-31 (month-end trading days)
Lehman (PERMNO 80599): last row 2008-09-30, MthRet -0.9968 (-99.7%), flag DE. June 2008 = -46%.
Duplicates: 711 PERMNO-months duplicated. Cause: multiple distributions in one month (e.g. MSFT Nov 2004 special dividend, Dec 2012 early dividends). All 711 have identical returns (checked with MthRet in subset) -> dropped, kept one.
Clean file: 189,737 rows -> data/crsp_monthly_clean.csv
Status: PASS
Implication: survivorship bias handled at source (bankruptcy loss captured, unlike Capital IQ check on 9 Dec).

**19 Dec | Turnover check (03_turnover.py)**
Prediction: ~22 additions/yr; stints ~1,200 (guess)
Result: 1,018 stints / 996 PERMNOs = 22 rejoins. Additions per year 2005-2025: mean 23.8, range 16-39. Spikes 2006-08 and 2015-17.
Stints saved: data/sp500_stints.csv (permno, ticker, mbrstartdt, mbrenddt), 1,018 rows.
Status: PASS
Implication: index churned fastest around 2008 (momentum crash period) -> context for "where it fails".

**19 Dec | MILESTONE: data pipeline (1 day late)**
.gitignore created (data/). git status confirmed data/ ignored.
First commit: f1ef7fb, 9 files ("Data pipeline: CRSP membership, monthly returns, checks").
Not yet pushed to GitHub.

**OPEN QUESTIONS (for signal day)**
- Dual share classes (e.g. GOOGL/GOOG): one company could enter the top decile twice. -> RESOLVED 22 Dec (keep both).
- MthRetFlg values GP / MP / NS / NT: missing or unreliable returns. Rule needed for stocks with gaps in the 12-1 window. -> RESOLVED 22 Dec (exclude if any missing return in window).
- Date matching: returns use month-end trading days; match membership and returns on year + month, not exact date.
- Column names differ: PERMNO (returns) vs permno (membership).

**19 Dec | Bugs hit (learning notes)**
- Comma vs +: f.write(a, b) passes 2 things; a + b glues text into 1.
- Positional args: drop_duplicates('a', 'b') put 'b' in the keep slot. Use a list + named argument: subset=['a', 'b'].
- A mask goes INSIDE df[ ] to pick rows; sorting the mask itself just reshuffles True/False.
- duplicated() = True/False per row; .sum() counts Trues (True = 1). drop_duplicates() = table with repeats removed.
- pd.something = pandas toolbox (read_csv, to_datetime); df.something = what the table does (head, drop_duplicates).
- Several columns: df[['a', 'b', 'c']] (outer = pick, inner = list).
- Each script starts with empty memory; files on disk only change when you write to them.
- Column names must match exactly (permno vs permnos vs PERMNO).
- with open(path, 'w') writes text only: str(x) + '\n'. to_csv does the same for whole tables.
- .copy() after cutting a table out of a bigger one avoids the "copy of a slice" warning.
- Make code prove its result: e.g. 190,448 - 711 - 189,737 = 0.

## 20-21 Dec 2026
No sessions. 20 Dec: Brevan Howard assessments. 21 Dec: family trip (night block planned, didn't happen).
Lesson: night sessions keep slipping; project sessions moved to daytime only from 22 Dec.

## 22 Dec 2026: rules + GitHub push + 12-1 signal

**22 Dec | DECISION: Dual share classes**
Decision: Keep both share classes as separate stocks (one PERMNO each), in both portfolio and benchmark.
Reason: matches index definition; same treatment as EW benchmark; no extra rule (fewer tunable choices); only ~3-5 dual-class companies out of ~500, so effect is tiny.
Limitation: a company can be double-weighted if both classes enter the top decile. Can check frequency later via PERMCO.
Status: DECISION

**22 Dec | DECISION: Missing returns in signal window**
Decision: A stock is ranked in month t only if it has a valid return for every month in its signal window. Any missing return -> excluded that month.
Reason: every stock ranked over the same window = fair comparison. Also handles flags NS/MP/GP automatically.
Limitation: slightly favours long-established stocks.
Status: DECISION

**22 Dec | GitHub push**
Repo: github.com/shivansh1000/SP500-Momentum-Backtest (public). Branch renamed master -> main. data/ not uploaded (checked on GitHub).
Status: DONE

**22 Dec | 12-1 signal built (05_signal.py)**
Prediction: grid ~264 months x 996 stocks; first signal Dec 2004
Result: grid 264 x 996 (pivot: rows = Year-Month, columns = PERMNO, values = MthRet). Signal = compounded returns over the 11 months before t, skipping t (growth = returns + 1 -> rolling(11) product -> shift(1) -> minus 1). First signal Dec 2004 (holds Jan 2005, start of in-sample). Missing month in window -> NaN (missing-return rule applied automatically).
Check: Dec 2004 signal: Sun (10078) +24.2%, Oracle (10104) -3.7%, MSFT (10107) +9.3%.
Status: PASS (hand check of one value still to do, 23 Dec)
Implication: signal row t and holding-return row t+1 are always one month apart -> no look-ahead by construction.

**22 Dec | Bugs hit (learning notes)**
- Read tracebacks from the bottom: last line = the error, the line naming your file = where.
- KeyError = "no column with that name". pivot wants column NAMES ('Year-Month'), not column data (df['Year-Month']).
- pivot vs pivot_table: pivot errors on duplicates (loud = good); pivot_table silently averages them.
- Don't overwrite data you still need: growth = df_new + 1, keep df_new.
- rolling / shift work on row positions, not dates: rows must be in date order with no gaps.
- Delimiter = character separating values in a text file (comma in CSV).
- Online snippets can be wrong (import pandas without "as pd").

## 24 Dec 2026 (00:58-02:05): 23 Dec work done at night (couldn't sleep)

**24 Dec | Hand check: signal (06_handcheck.py)**
Prediction: Sun (10078) Dec 2004 signal = compounded Jan-Nov 2004 returns = 0.241611; 11 rows
Result: 11 rows; computed directly from raw returns = 0.241611 = grid value.
Status: PASS. No look-ahead: rolling(11) + shift(1) logic confirmed.

**24 Dec | Member grid (07_member_grid.py)**
Method: membership at each month-end (last trading day of month, via groupby + transform('max')), pivot -> True/False with .notna().
Result: 132,557 stock-months (~502/month). Grid 264 x 975. Lehman: 2008-08 True, 2008-09 False (removed 16 Sept).
21 PERMNOs never members at a month-end: all 1-4 day stints = spin-offs added on spin-off day and removed within days (YUMC, AA, VSM, REZI, NVT, KTB, FTRE, PHIN, KLG, ...). Correctly excluded (never buyable at formation).
Saved: data/member_grid.csv. To reindex to 996 columns (all False) in backtest for alignment.
Status: PASS

**24 Dec | DECISION: Benchmark universe**
Decision: Benchmark = equal-weighted average next-month return of the same eligible pool as the strategy (member at month-end AND valid signal).
Reason: isolates the momentum selection; only difference between portfolio and benchmark is picking the top 10%.
Status: DECISION

**24 Dec | Bugs hit (learning notes)**
- & runs before == and <=: wrap each condition in ( ) when combining with &.
- a <= column <= b doesn't work on pandas columns: split into two conditions.
- Round for presentation, never for verification.
- groupby + transform('max'): answer per group, written back onto every row (same length as table). Plain .max() gives one row per group.
- A table made from another (grouped = df[...]) is separate: adding a column to df doesn't add it to grouped. Code runs top to bottom.
- pivot(...).notna() = True/False grid in one step (no fillna warning).
- Sets: unique items; A - B = items in A not in B. .isin(list) = "is one of" mask.
- Yellow squiggle in VS Code = problem before running (e.g. name not defined).

**Next (24 Dec, 10:00): backtest part A (load + align 3 grids; save returns_grid.csv from 05_signal.py), then one month by hand, then loop.**

## 25 Dec 2026: backtest engine

**25 Dec | Backtest part A: load + align (08_backtest.py)**
Saved returns grid from 05_signal.py -> data/returns_grid.csv. Loaded signal, member, returns grids with index_col=0 (months as row labels). member reindexed to signal's 996 columns (21 spin-offs = all False).
Result: all three grids 264 x 996.
Status: PASS

**25 Dec | Backtest part B: one month by hand (Dec 2004 -> Jan 2005)**
Prediction: eligible a bit under 500; top decile ~50
Result: 497 eligible; cutoff (90th percentile) = +41.9% 11-month return; 50 stocks in top decile. Jan 2005: portfolio -1.83%, benchmark -2.91% (+1.1 pp; one month = noise).
Status: PASS

**25 Dec | MILESTONE: gross in-sample backtest runs (1 day late)**
Method: loop over formation months 2004-12 to 2016-11. Each month: eligible = member at month-end AND valid signal; top decile = scores >= 90th percentile (~50 stocks); portfolio = equal-weight mean of next-month returns; benchmark = equal-weight mean of all eligible.
Result: 144 months (Jan 2005 - Dec 2016). First row matches hand calculation (2005-01: -0.0183 vs -0.0291).
OOS (2017+) not computed. Saved data/bt_insample.csv.
Status: PASS
Open: next-month returns that are NaN are skipped by .mean() (implicit assumption); check how often this happens.

**25 Dec | Bugs hit (learning notes)**
- index_col=0 is an option for read_csv: use the first column as row labels.
- reindex(columns=..., fill_value=False): force a grid to have exactly these columns; new ones filled.
- .sum / .min without () = the method itself, not the result.
- [x] wraps x in a list (one item); list(x) converts x into a list of its items.
- quantile(0.9) = value that 90% of the data sits below.
- .index after filtering = the labels (PERMNOs) of the rows that passed.
- Loop: write the routine once; for i in range(...) repeats it; indented lines repeat, unindented lines after run once.
- results.append({...}) adds one row (a dictionary) per round; pd.DataFrame(results) turns the list into a table.
- Load data once, outside the loop.

---

## Open actions
- [x] Prices decision + pull monthly returns
- [x] Collapse to stints; .gitignore; first commit
- [x] Push repo to GitHub (22 Dec)
- [x] Decide dual-class + missing-return rules (22 Dec)
- [x] Tue 22: 12-1 signal
- [x] Hand-check one signal value (24 Dec)
- [x] Member grid (24 Dec)
- [x] Backtest engine: load + align grids, one month by hand, loop (25 Dec)
- [ ] In-sample results: CAGR, vol, Sharpe, max drawdown, hit rate, turnover + compare to published momentum
- [ ] Add missing sections to spec (data section now = CRSP)

