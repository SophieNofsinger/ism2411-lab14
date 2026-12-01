# clean.py
# Author: Sophia Nofsinger
# Module 14 Lab: Clean a messy Sales CSV

# Reflection 1: I think deciding whether to drop or fill is the most ambiguous. I would want to know why the information is missing and whether it could affect the accuracy of the data.
# Reflection 2: Yes, my comments explain why I made each decision. I explained why rows missing order information were dropped, why missing quantities were filled with the average, and why duplicates and incorrect quantities were removed.
# Reflection 3: The biggest thing I noticed was how far apart the average and the median quantity sold were. The average was 11.56, but the median was only 3.

import pandas as pd

# Exercise 1: Inspect
print("--- Exercise 1 ---")
df = pd.read_csv("unit4/ism2411-lab14/data/messy_sales.csv")
print(df.info())
print(df.isnull().sum())

# Data Quality Issues:
# 1. Customer ID has 362 missing values.
# 2. Region has 111 missing values.
# 3. Order Date has 25 missing values.
# 4. Unit Price is stored as a string instead of a numeric type.
# 5. Order Date is stored as a string instead of a datetime type.   

# Exercise 2: Standardize column names
print("--- Exercise 2 ---")
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())

# Exercise 3: Handle missing values
print("--- Exercise 3 ---")
print("Shape before:", df.shape) # Show original number of rows
df = df.dropna(subset=["order_id", "order_date"]) # Drop rows missing important order info
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean()) # Fill missing quantities with average quantity sold
print("Shape after:", df.shape) # Show new number of rows
print(df.isnull().sum()) # Check for remaining missing values

# Exercise 4: Fix types
print("--- Exercise 4 ---")
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Invalid dates:", df["order_date"].isnull().sum())
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False)
df["unit_price"] = df["unit_price"].astype(float)
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)

# Exercise 5: Check duplicates
print("--- Exercise 5 ---")
print("Duplicates:", df.duplicated().sum())
df = df.drop_duplicates()
print("Shape after removing duplicates:", df.shape)

# Exercise 6: Describe
print("--- Exercise 6 ---")
print(df.describe())
# The average quantity sold is 11.56, while the median is only 3. This is probably caused by unusually large orders.
df = df[df["quantity_sold"] != 9999]
# The maximum quantity sold is 9999, which is not a realistic order, it's a placeholder value.
# Negative revenue can represent customer returns, so those values should be kept.
print("Shape after removing incorrect quantities:", df.shape)

# Exercise 7: Save
print("--- Exercise 7 ---")
df.to_csv("unit4/ism2411-lab14/data/clean_sales.csv", index=False)
df_check = pd.read_csv("unit4/ism2411-lab14/data/clean_sales.csv")
print(df_check.info())
df_check = pd.read_csv("unit4/ism2411-lab14/data/clean_sales.csv", parse_dates=["order_date"])
print(df_check.info())