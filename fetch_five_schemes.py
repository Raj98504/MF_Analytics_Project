import requests
import pandas as pd
import os

scheme_codes = {
    "SBI Bluechip": "119551",
    "ICICI Bluechip": "120503",
    "Nippon Large Cap": "118632",
    "Axis Bluechip": "119092",
    "Kotak Bluechip": "120841"
}

all_nav_data = []

for fund, code in scheme_codes.items():

    print("\nFetching:", fund)

    url = f"https://api.mfapi.in/mf/{code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()

        actual_name = data["meta"]["scheme_name"]

        print("Actual Scheme:", actual_name)

        df = pd.DataFrame(data["data"])

        df["scheme_code"] = code
        df["scheme_name"] = actual_name

        all_nav_data.append(df)

        print("NAV Records:", len(df))

    except Exception as e:
        print("Error fetching", fund, ":", e)

if all_nav_data:

    final_df = pd.concat(all_nav_data, ignore_index=True)

    os.makedirs("data/raw", exist_ok=True)

    final_df.to_csv(
        "data/raw/five_schemes_nav.csv",
        index=False
    )

    print("\nTotal NAV Records:", len(final_df))
    print("NAV data saved successfully!")

else:
    print("No valid NAV data collected.")