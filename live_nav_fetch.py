import requests
import pandas as pd

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url, timeout=30)

response.raise_for_status()

data = response.json()

scheme_name = data["meta"]["scheme_name"]

nav_data = data["data"]

df = pd.DataFrame(nav_data)

df["scheme_name"] = scheme_name

df.to_csv("data/raw/live_nav.csv", index=False)

print("Scheme Name:", scheme_name)
print("\nFirst five records:")
print(df.head())

print("\nTotal NAV records:", len(df))

print("\nNAV data extracted successfully!")