# Bluestock – Mutual Fund Analytics Project

ABOUT THE PROJECT 

This project is part of my Data Analyst internship at Bluestock Fintech. The main purpose of this project is to explore mutual fund data and understand different trends in the financial domain using Python.

During this project, I worked with different datasets related to mutual fund schemes, NAV, Asset Under Management (AUM), SIP investments, benchmark indices, and investor transactions.

I used Python libraries to clean, analyse, and visualize the data. This helped me understand how raw financial data can be converted into useful information and insights.

# Project Objectives

- Understand the structure of mutual fund datasets.
- Analyse historical NAV movements of different schemes.
- Study AUM trends across fund houses.
- Explore monthly SIP inflows and SIP account growth.
- Compare inflows across different mutual fund categories.
- Analyse benchmark index performance.
- Understand investor transactions and demographics.
- Identify important patterns through Exploratory Data Analysis (EDA).

# Tools and Technologies

The following tools and libraries were used:

- Python – Main programming language.
- Pandas – Data loading, cleaning, and manipulation.
- NumPy – Numerical operations.
- Matplotlib & Seaborn – Data visualization.
- Plotly – Interactive charts.
- Jupyter Notebook – Data analysis and documentation.
- VS Code – Development environment.
- Git & GitHu – Version control and project management.

# Project Structure

```text
MF_Analytics_Project/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebook/
│
├── reports/
│   ├── eda_charts/
│   ├── data_quality_summary.txt
│   └── EDA_Analysis.ipynb
│
├── sql/
│
├── amfi_validation.py
├── data_cleaning.py
├── data_ingestion.py
├── eda_analysis.py
├── fetch_five_schemes.py
├── fund_master_analysis.py
├── live_nav_fetch.py
├── return_analysis.py
├── visualization.py
│
├── requirements.txt
└── .gitignore

# Work Completed

# 1. Data Ingestion and Exploration
- Loaded the available CSV datasets using Pandas.
- Checked dataset shapes, columns, data types, and sample records.
- Explored the available mutual fund information.

# 2. Data Cleaning
- Identified missing values and checked duplicate records.
- Cleaned the five-scheme NAV dataset.
- Removed invalid NAV values.
- Checked AMFI scheme codes against the Fund Master dataset.

# 3. Exploratory Data Analysis (EDA)
Created 15 visualizations to understand different aspects of mutual fund data.

Some of the areas covered include:

- Daily NAV trends.
- AUM growth by fund house.
- Monthly SIP inflows.
- Active SIP accounts.
- New SIP accounts.
- SIP AUM growth.
- SIP year-on-year growth.
- Category-wise inflows.
- Folio growth.
- Mutual fund returns.
- Benchmark index performance.
- Sector-wise portfolio holdings.
- Investor transaction patterns.
- State-wise investor distribution.
- Age-group-wise investor distribution.

Both PNG and interactive HTML versions of the charts are available in the `reports/eda_charts/` folder.

# 4. Key EDA Findings

Based on the analysis, I documented 10 important findings covering:

- Mutual fund NAV coverage.
- AUM statistics.
- SIP inflow growth.
- Active SIP account trends.
- New SIP account trends.
- Category-wise net inflows.
- Mutual fund folio growth.
- Benchmark index performance.
- Investor transaction patterns.
- Investor demographics.

# Project Outcome

Working on this project gave me practical experience in handling financial datasets, cleaning data, performing exploratory analysis, and creating visualizations.
It also helped me understand how Python and data analytics can be used to explore mutual fund trends and investor behaviour.
This project is an important part of my learning experience in the Data Analytics domain.

*Project:* Mutual Fund Analytics  
*Organization:* Bluestock Fintech  
*Domain: Data Analytics / FinTech  
Tools:* Python, Pandas, NumPy, Matplotlib, Seaborn, Plotly, Jupyter Notebook
