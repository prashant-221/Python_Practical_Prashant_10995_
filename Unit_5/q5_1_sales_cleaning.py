# Name: Prashant | Roll No: 10995 | Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation
import numpy as np
import pandas as pd

pd.set_option("display.width", 120)
rows = [
    (1001, "2026-01-05", "North", "Electronics", "Laptop", 3, 55000),
    (1002, "2026-01-07", "South", "Furniture", "Chair", 10, 2500),
    (1003, "2026-01-09", "East", "Electronics", "Phone", np.nan, 20000),
    (1004, "2026-01-12", "West", "Stationery", "Pen Box", 50, 120),
    (1005, "2026-01-15", "North", "Furniture", "Desk", 4, np.nan),
    (1006, "2026-01-18", None, "Electronics", "Tablet", 6, 30000),
    (1007, "2026-01-20", "South", "Stationery", "Notebook", 80, 60),
    (1008, "2026-01-22", "East", "Furniture", "Sofa", 2, 40000),
    (1009, "2026-01-25", "West", "Electronics", "Monitor", 5, 12000),
    (1010, "2026-01-28", "North", None, "Mouse", 25, 600),
    (1011, "2026-02-01", "South", "Electronics", "Laptop", 2, 55000),
    (1012, "2026-02-04", "East", "Stationery", "Marker", 40, 35),
    (1013, "2026-02-06", "West", "Furniture", "Shelf", 7, 3200),
    (1014, "2026-02-09", "North", "Electronics", "Phone", 8, 20000),
    (1015, "2026-02-12", "South", "Stationery", "Stapler", np.nan, 150),
    (1004, "2026-01-12", "West", "Stationery", "Pen Box", 50, 120),   # duplicate
    (1008, "2026-01-22", "East", "Furniture", "Sofa", 2, 40000),      # duplicate
]
df = pd.DataFrame(rows, columns=["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"])
df["Date"] = pd.to_datetime(df["Date"])

print("RAW DATA:", df.shape); print(df, "\n")
print("Missing values:\n", df.isna().sum(), "\n")
print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates().reset_index(drop=True)
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
print("After cleaning:", df.shape, "| Missing left:", int(df.isna().sum().sum()), "\n")

# Series arithmetic with index alignment on Order_ID
units = df.set_index("Order_ID")["Units_Sold"]
price = df.set_index("Order_ID")["Unit_Price"]
total = units * price
df["Total_Sales"] = df["Order_ID"].map(total)

print("loc  - Region North, selected cols:\n", df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]], "\n")
print("loc  - Total_Sales > 100000:\n", df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Product", "Total_Sales"]], "\n")
print("iloc - first 3 rows, first 5 cols:\n", df.iloc[:3, :5], "\n")

print("Grouped by Region:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")
print("Grouped by Category:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")
print("Describe:\n", df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))
