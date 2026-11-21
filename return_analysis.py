import pandas as pd

# Load cleaned NAV data
df = pd.read_csv("data/processed/cleaned_five_schemes_nav.csv")

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# Sort data by fund and date
df = df.sort_values(["scheme_name", "date"])

# Calculate returns
results = []

periods = {
    "1-Year Return (%)": 365,
    "3-Year Return (%)": 365 * 3,
    "5-Year Return (%)": 365 * 5
}

for scheme, group in df.groupby("scheme_name"):

    group = group.sort_values("date")

    latest_date = group["date"].max()
    latest_nav = group.loc[group["date"] == latest_date, "nav"].iloc[-1]

    fund_result = {"Fund Name": scheme}

    for period_name, days in periods.items():

        target_date = latest_date - pd.Timedelta(days=days)

        # Find the closest available NAV on or before target date
        previous_data = group[group["date"] <= target_date]

        if not previous_data.empty:
            previous_nav = previous_data.iloc[-1]["nav"]

            return_pct = ((latest_nav - previous_nav) / previous_nav) * 100

            fund_result[period_name] = round(return_pct, 2)
        else:
            fund_result[period_name] = "Insufficient Data"

    results.append(fund_result)

# Create results table
returns_df = pd.DataFrame(results)

print("\nMUTUAL FUND RETURN ANALYSIS")
print(returns_df.to_string(index=False))

# Save results
returns_df.to_csv(
    "data/processed/fund_return_analysis.csv",
    index=False
)

print("\nReturn analysis completed successfully!")
print("Results saved in data/processed/fund_return_analysis.csv")