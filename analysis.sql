-- U.S. Auto Market vs. the Fed (2019-2026)
-- Sources (FRED): FEDFUNDS, TERMCBAUTO48NS, TOTALSA
-- Join the three monthly series into one analysis table.

DROP TABLE IF EXISTS monthly_auto_market;
CREATE TABLE monthly_auto_market AS
SELECT f.observation_date AS month,
       f.FEDFUNDS AS fed_funds_rate,
       a.TERMCBAUTO48NS AS auto_loan_apr_48m,
       v.TOTALSA AS vehicle_sales_saar
FROM fed_funds_rate f
LEFT JOIN auto_loan_apr_48m a
  ON a.observation_date = f.observation_date
LEFT JOIN vehicle_sales v
  ON v.observation_date = f.observation_date
WHERE f.observation_date >= '2019-01-01'
ORDER BY f.observation_date;

-- Peaks
SELECT MAX(fed_funds_rate) AS fed_peak,
       MAX(auto_loan_apr_48m) AS apr_peak,
       MIN(vehicle_sales_saar) AS sales_low
FROM monthly_auto_market;
