import pandas as pd
import os

# Create output folder
os.makedirs("data/processed", exist_ok=True)

# Load NAV data
df = pd.read_csv("data/raw/five_schemes_nav.csv")

print("Original Dataset Shape:", df.shape)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Convert date column into datetime format
df["date"] = pd.to_datetime(df["date"], format="%d-%m-%Y", errors="coerce")

# Convert NAV into numeric format
df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

# Remove rows with missing essential values
df = df.dropna(subset=["date", "nav", "scheme_code", "scheme_name"])

# Remove zero or negative NAV values
df = df[df["nav"] > 0]

# Sort data
df = df.sort_values(by=["scheme_name", "date"])

# Save cleaned data
df.to_csv("data/processed/cleaned_five_schemes_nav.csv", index=False)

print("\nCleaned Dataset Shape:", df.shape)
print("\nData cleaning completed successfully!")