import pandas as pd

# Load cleaned NAV data
df = pd.read_csv("data/processed/cleaned_five_schemes_nav.csv")

print("Zero NAV records:", len(df[df["nav"] <= 0]))

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# Display basic information
print("Dataset Shape:", df.shape)

print("\nFirst 5 Records:")
print(df.head())

# Summary statistics
print("\nNAV Summary:")
print(df["nav"].describe())

# Number of records for each scheme
print("\nRecords Per Mutual Fund:")
print(df["scheme_name"].value_counts())

# NAV range for each scheme
print("\nNAV Range:")
print(df.groupby("scheme_name")["nav"].agg(["min", "max", "mean"]))

 # Check records with zero NAV

zero_nav = df[df["nav"] <= 0]

print("\nZero NAV Records:")
print(zero_nav)

print("\nTotal Zero NAV Records:", len(zero_nav))