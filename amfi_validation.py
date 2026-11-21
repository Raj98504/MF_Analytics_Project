import pandas as pd
import glob

# Find Fund Master and NAV History CSV files
fund_file = glob.glob("data/raw/*fund_master.csv")[0]
nav_file = glob.glob("data/raw/*nav_history.csv")[0]

# Load datasets
fund_master = pd.read_csv(fund_file)
nav_history = pd.read_csv(nav_file)

# Get unique AMFI codes
fund_codes = set(fund_master["amfi_code"])
nav_codes = set(nav_history["amfi_code"])

# Find missing codes
missing_codes = fund_codes - nav_codes

print("TOTAL FUND MASTER CODES:", len(fund_codes))
print("TOTAL NAV HISTORY CODES:", len(nav_codes))

print("\nAMFI CODE VALIDATION")

if len(missing_codes) == 0:
    print("All AMFI codes exist in NAV History!")
else:
    print("Missing AMFI Codes:", missing_codes)

print("\nVALIDATION SUMMARY")
print("Valid Codes:", len(fund_codes) - len(missing_codes))
print("Missing Codes:", len(missing_codes))