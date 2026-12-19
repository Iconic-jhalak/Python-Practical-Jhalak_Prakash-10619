import pandas as pd
import numpy as np

# 1. Create DataFrame with 15 transactions + NaNs + 2 duplicate rows
data = [
    ["O101", "2026-01-01", "North", "Electronics", "Laptop", 2, 55000],
    ["O102", "2026-01-02", "South", "Furniture", "Chair", 5, 3200],
    ["O103", "2026-01-03", "East", "Electronics", "Mouse", np.nan, 800],
    ["O104", "2026-01-04", "West", "Stationery", "Notebook", 20, 120],
    ["O105", "2026-01-05", np.nan, "Furniture", "Desk", 3, 7500],
    ["O106", "2026-01-06", "North", "Electronics", "Keyboard", 4, np.nan],
    ["O107", "2026-01-07", "South", "Stationery", "Pen Pack", 15, 150],
    ["O108", "2026-01-08", "East", "Furniture", "Lamp", 6, 1200],
    ["O109", "2026-01-09", "West", "Electronics", "Monitor", 2, 14000],
    ["O110", "2026-01-10", "North", np.nan, "Chair", 4, 3200],
    ["O111", "2026-01-11", "South", "Electronics", "Mouse", 8, 800],
    ["O112", "2026-01-12", "East", "Stationery", "Notebook", 12, 120],
    ["O113", "2026-01-13", "West", "Furniture", "Desk", np.nan, 7500],
    ["O114", "2026-01-14", "North", "Stationery", "Folder", 10, 200],
    ["O115", "2026-01-15", "South", "Electronics", "Laptop", 1, 55000],
    # 2 Intentional Duplicate Rows
    ["O101", "2026-01-01", "North", "Electronics", "Laptop", 2, 55000],
    ["O107", "2026-01-07", "South", "Stationery", "Pen Pack", 15, 150],
]

cols = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=cols)

# 2. Remove duplicates
df = df.drop_duplicates().reset_index(drop=True)

# 3. Impute missing values (median for numeric, mode for categorical)
for col in ["Units_Sold", "Unit_Price"]:
    df[col] = df[col].fillna(df[col].median())

for col in ["Region", "Category"]:
    df[col] = df[col].fillna(df[col].mode()[0])

# 4. Compute Total_Sales via Series arithmetic & index alignment
units = df["Units_Sold"]
prices = df["Unit_Price"]
df["Total_Sales"] = units * prices

# 5. Filtering with loc & iloc
high_sales = df.loc[df["Total_Sales"] >= 10000, ["Order_ID", "Region", "Product", "Total_Sales"]]
first_five = df.iloc[:5, [0, 2, 4, 7]]

# 6. Grouped summaries & describe()
grouped = df.groupby(["Region", "Category"])["Total_Sales"].agg(["sum", "mean", "count"])

print("--- FIRST 5 ROWS (iloc) ---")
print(first_five)

print("\n--- HIGH VALUE ORDERS >= 10000 (loc) ---")
print(high_sales)

print("\n--- GROUPED SUMMARY (Region & Category) ---")
print(grouped)

print("\n--- DESCRIPTIVE STATISTICS ---")
print(df.describe())