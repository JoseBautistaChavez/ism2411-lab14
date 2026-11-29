# Self Reflection Questions
# 1. Filling in values with means feels ambiguous to me since replacing blank values with averages
#    doesn't feel right, because those aren't real values. I would have to know if it's acceptable
#    to do this with real data as I don't want to overestimate or underestimate sales.
# 2. I went back and edited my comments to include explanations as to why I made certain decisions,
#    so it can be understood from a business viewpoint.   
# 3. I was able to catch placeholder values that I wouldn't have caught at first glance, which in
#    this case were the 9,999 unit outliers.
import pandas as pd
df = pd.read_csv('data/messy_sales.csv')

# --- Exercise 1 ---
print("--- Exercise 1 ---")
print(df.info())
print(df.isnull().sum())
# Out of all columns, Customer ID has the most values missing at ~7.5% (362 out of 4,800).
# Unit Price should be a float, not a string.
# There are missing values of 0 for Product Category & Customer ID.

# --- Exercise 2 ---
print("--- Exercise 2 ---")
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns)

# --- Exercise 3 ---
print("--- Exercise 3 ---")
print("--- Before: ---", df.shape)
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())
# This fills in blank values with the mean of the sales data, so the average stays consistent while
# keeping the rest of the information from other columns such as revenue for example.
df = df.dropna(subset=["order_id", "order_date"])
# This tells pandas to check these columns for blank values so it doesn't delete a row. There is
# optional information such as region and customer_id that shouldn't cause orders to not be tracked
# if missing.
print("--- After: ---", df.shape)

# --- Exercise 4 ---
print("--- Exercise 4 ---")
df["order_date"] = pd.to_datetime(df["order_date"], errors = "coerce")
print("NaT Dates:", df["order_date"].isnull().sum())
df["unit_price"] = df["unit_price"].str.replace("$", "").str.replace(",", "").astype(float)
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)

# --- Exercise 5 ---
print("--- Exercise 5 ---")
print("Duplicates:", df.duplicated().sum())
df.drop_duplicates()
print(df.shape)

# --- Exercise 6 ---
print("--- Exercise 6 ---")
print(df.describe())
# Some odd things I noticed are that the minimum unit_price and revenue amounts are negative (could
# be refunds?), the maximum quantity_sold value is 9999 (outlier), and the minimum for quantity_sold
# is 0.
df = df[df["quantity_sold"] != 9999]
# I removed all values that are $9999 as those are confirmed to be placeholders, not actual sales. I
# don't want these large numbers to affect the averages.
print(df.shape)

# --- Exercise 7 ---
print("--- Exercise 7 ---")
df.to_csv("data/clean_sales.csv", index=False)
df = pd.read_csv("data/clean_sales.csv")
print(df.info)
df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print(df.info)