import pandas as pd
import os

# Location of CSV files
folder = "data/raw"

# Read all CSV files
for file in os.listdir(folder):

    if file.endswith(".csv"):

        path = os.path.join(folder, file)

        # Load CSV file
        df = pd.read_csv(path)

        print("\n============================")
        print("FILE NAME:", file)

        # Number of rows and columns
        print("\nShape:")
        print(df.shape)

        # Column names and data types
        print("\nData Types:")
        print(df.dtypes)

        # First five records
        print("\nFirst Five Records:")
        print(df.head())

        # Missing values
        print("\nMissing Values:")
        print(df.isnull().sum())