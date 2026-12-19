# U.S. Auto Market vs. the Fed: What Happens in 2027?

**By James Silva — Data Analyst** · SQL · Tableau · Python

![Dashboard](dashboard-v2.png)

## The Question
If the Federal Reserve raises interest rates in 2027, what happens to car loan payments, vehicle sales, and late payments in the United States — and who gets hit hardest?

## Key Finding
**Sales survive. Payments rise. Weak-credit buyers lose.**
Car loan rates follow the Fed with a lag and come down slower. Sales recovered to ~16M even at peak loan rates, but 90+ day late payments are already at a record **5.66%** — the highest since 2003.

## Data
95 months (2019-2026) of real Federal Reserve data, joined by month in SQL:
- [FEDFUNDS](https://fred.stlouisfed.org/series/FEDFUNDS) — Fed policy rate, monthly
- [TERMCBAUTO48NS](https://fred.stlouisfed.org/series/TERMCBAUTO48NS) — new-car loan APR (48 months), quarterly
- [TOTALSA](https://fred.stlouisfed.org/series/TOTALSA) — total vehicle sales, monthly
- New York Fed, Household Debt and Credit 2026 Q3 — late payments
- Experian, Automotive Finance Market Q3 2026 — payment scenario baselines

## Findings
1. **Loan rates follow the Fed, late.** Fed rose to 5.33% (2023); car loan APR peaked later at 8.65% (May 2024). When the Fed fell to 3.88%, loan rates stayed at 7.47%.
2. **Expensive loans did not kill sales.** Sales crashed in 2020 (~9M, COVID) and 2022 (~13M, chip shortage), then recovered to ~16M despite the most expensive loans.
3. **2027 payment scenarios** (+0/+50/+100 bps): new-car payment $703 to $713 to $723/month. A weak-credit used-car buyer pays $478 to $491/month and $10,340 in interest on a $25,000 car.
4. **Late payments are at a record.** 5.66% of auto loan balances were 90+ days late in Q3 2026 (NY Fed), up from 5.02% a year earlier.

## Recommendation
If rates rise in 2027, watch delinquency, not sales volume. Lenders and dealers should expect longer loan terms (72-84 months) and more stress in subprime used-car loans first.

## Tools & Methods
- **SQL** (`analysis.sql`): joined three FRED series by month into one analysis table; handled quarterly APR gaps with LEFT JOIN.
- **Tableau**: two line charts (Fed vs APR; sales vs APR).
- **Python** (`auto_market_chart.py`): reproducible charts from the joined CSV.
- **Presentation** (`Data-Night-Auto-Market-2027.html`): election-night style summary for non-technical readers.

## Limitations
Correlation is not causation. Manufacturer incentives (e.g., 0% APR offers) can break the Fed to payment relationship. APR data is quarterly, so monthly gaps are real, not errors.

## Sources
Federal Reserve Bank of St. Louis (FRED) · Federal Reserve Bank of New York, Household Debt and Credit 2026 Q3 (Nov 10, 2026) · Experian, State of the Automotive Finance Market Q3 2026 · Federal Reserve, Summary of Economic Projections, December 2026 (median rate 4.6% at end of 2027).
