import pandas as pd

# Load Fund Master dataset
import glob

file_path = glob.glob("data/raw/*fund_master.csv")[0]
df = pd.read_csv(file_path)

print("TOTAL NUMBER OF FUNDS:", len(df))

# Unique fund houses
print("\nUNIQUE FUND HOUSES:")
print(df["fund_house"].unique())

# Unique categories
print("\nUNIQUE CATEGORIES:")
print(df["category"].unique())

# Unique sub-categories
print("\nUNIQUE SUB-CATEGORIES:")
print(df["sub_category"].unique())

# Unique risk grades
print("\nUNIQUE RISK GRADES:")
print(df["risk_category"].unique())

# Count funds by category
print("\nNUMBER OF FUNDS BY CATEGORY:")
print(df["category"].value_counts())

# Count funds by risk category
print("\nNUMBER OF FUNDS BY RISK CATEGORY:")
print(df["risk_category"].value_counts())