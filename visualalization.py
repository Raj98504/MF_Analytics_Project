import pandas as pd
import matplotlib.pyplot as plt

# Load return analysis results
df = pd.read_csv("data/processed/fund_return_analysis.csv")

# Shorten fund names for chart readability
df["Fund Name"] = df["Fund Name"].str.replace(
    " Fund - Direct Plan - Growth Option", "", regex=False
).str.replace(
    " Fund - Direct Plan - Growth", "", regex=False
).str.replace(
    " (erstwhile Bluechip)", "", regex=False
)

# Select return columns
return_columns = [
    "1-Year Return (%)",
    "3-Year Return (%)",
    "5-Year Return (%)"
]

# Create comparison chart
df.plot(
    x="Fund Name",
    y=return_columns,
    kind="bar",
    figsize=(12, 6)
)

plt.title("Mutual Fund Return Comparison")
plt.xlabel("Mutual Funds")
plt.ylabel("Return (%)")
plt.xticks(rotation=25, ha="right")
plt.legend(title="Return Period")
plt.tight_layout()

# Save chart
plt.savefig("data/processed/fund_return_comparison.png")

plt.show()

print("Chart saved successfully!")