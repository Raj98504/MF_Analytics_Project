USE bluestock_mutual_fund;


SELECT
    f.scheme_name,
    n.date,
    n.nav
FROM fund_master f
JOIN nav_history n
    ON f.amfi_code = n.amfi_code
JOIN (
    SELECT amfi_code, MAX(date) AS latest_date
    FROM nav_history
    GROUP BY amfi_code
) latest
    ON n.amfi_code = latest.amfi_code
    AND n.date = latest.latest_date;




SELECT
    f.scheme_name,
    n.date,
    n.nav
FROM fund_master f
JOIN nav_history n
    ON f.amfi_code = n.amfi_code
JOIN (
    SELECT amfi_code, MAX(date) AS latest_date
    FROM nav_history
    GROUP BY amfi_code
) latest
    ON n.amfi_code = latest.amfi_code
    AND n.date = latest.latest_date
ORDER BY n.nav DESC
LIMIT 10;

SELECT
    fund_house,
    SUM(aum_crore) AS historical_aum_total
FROM aum_by_fund_house
GROUP BY fund_house
ORDER BY historical_aum_total DESC;


SELECT
    month,
    sip_inflow_crore,
    yoy_growth_pct
FROM monthly_sip_inflows
ORDER BY sip_inflow_crore DESC
LIMIT 10;


SELECT
    category,
    ROUND(SUM(net_inflow_crore), 2) AS total_inflow_crore
FROM category_inflows
GROUP BY category
ORDER BY total_inflow_crore DESC;


SELECT
    month,
    total_folios_crore,
    equity_folios_crore,
    debt_folios_crore
FROM industry_folio_count
ORDER BY STR_TO_DATE(
    CONCAT(month, '-01'), '%Y-%m-%d'
);


SELECT
    fund_house,
    date,
    aum_crore
FROM aum_by_fund_house
WHERE date = (
    SELECT MAX(date)
    FROM aum_by_fund_house
)
ORDER BY aum_crore DESC;


SELECT
    month,
    sip_inflow_crore,
    yoy_growth_pct
FROM monthly_sip_inflows
ORDER BY month;



SELECT
    first_record.month AS first_month,
    last_record.month AS latest_month,
    first_record.sip_inflow_crore AS first_inflow,
    last_record.sip_inflow_crore AS latest_inflow,
    ROUND(
        (last_record.sip_inflow_crore -
         first_record.sip_inflow_crore)
        * 100.0 / first_record.sip_inflow_crore,
        2
    ) AS growth_percentage
FROM
    (
        SELECT month, sip_inflow_crore
        FROM monthly_sip_inflows
        ORDER BY month ASC
        LIMIT 1
    ) AS first_record
CROSS JOIN
    (
        SELECT month, sip_inflow_crore
        FROM monthly_sip_inflows
        ORDER BY month DESC
        LIMIT 1
    ) AS last_record;



SELECT
    category,
    COUNT(*) AS total_schemes
FROM fund_master
GROUP BY category
ORDER BY total_schemes DESC;



SELECT
    f.category,
    ROUND(AVG(n.nav), 2) AS average_nav
FROM fund_master f
JOIN nav_history n
    ON f.amfi_code = n.amfi_code
GROUP BY f.category;



SELECT
    f.category,
    f.scheme_name,
    MAX(n.nav) AS highest_nav
FROM fund_master f
JOIN nav_history n
    ON f.amfi_code = n.amfi_code
GROUP BY
    f.category,
    f.amfi_code,
    f.scheme_name
ORDER BY f.category, highest_nav DESC;


SELECT
    scheme_name,
    category,
    expense_ratio_pct
FROM fund_master
ORDER BY expense_ratio_pct DESC
LIMIT 10;



SELECT
    scheme_name,
    category,
    expense_ratio_pct
FROM fund_master
ORDER BY expense_ratio_pct ASC
LIMIT 10;


SELECT
    scheme_name,
    category,
    min_sip_amount
FROM fund_master
ORDER BY min_sip_amount DESC
LIMIT 10;



SELECT
    scheme_name,
    category,
    min_lumpsum_amount
FROM fund_master
ORDER BY min_lumpsum_amount DESC
LIMIT 10;




SELECT
    risk_category,
    COUNT(*) AS total_schemes
FROM fund_master
GROUP BY risk_category
ORDER BY total_schemes DESC;


SELECT
    fund_house,
    COUNT(*) AS total_schemes
FROM fund_master
GROUP BY fund_house
ORDER BY total_schemes DESC;



SELECT
    category,
    ROUND(AVG(expense_ratio_pct), 2) AS avg_expense_ratio
FROM fund_master
GROUP BY category
ORDER BY avg_expense_ratio DESC;


SELECT
    plan,
    COUNT(*) AS total_schemes
FROM fund_master
GROUP BY plan
ORDER BY total_schemes DESC;


SELECT
    YEAR(STR_TO_DATE(launch_date, '%Y-%m-%d')) AS launch_year,
    scheme_name,
    fund_house,
    category
FROM fund_master
WHERE launch_date IS NOT NULL
ORDER BY launch_year, scheme_name;


SELECT
    f.amfi_code,
    f.scheme_name
FROM fund_master f
LEFT JOIN nav_history n
    ON f.amfi_code = n.amfi_code
WHERE n.amfi_code IS NULL;
