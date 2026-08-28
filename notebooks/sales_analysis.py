import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_excel(
    "data/Retail_Sales_Practice_Dataset.xlsx",
    sheet_name="Sales_Data"
)

print(df.head())

print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())
print("\nBefore Cleaning:")
print(df.isnull().sum())


# Customer Name fix
df["Customer_Name"] = df["Customer_Name"].fillna("Unknown")


# Region fix
df["Region"] = df["Region"].fillna("Unknown")


# Unit Price fix
median_price = df["Unit_Price"].median()

df["Unit_Price"] = df["Unit_Price"].fillna(median_price)


print("\nDuplicate Before Cleaning:")
print(df.duplicated().sum())

print("\nDuplicate Rows:")
print(df[df.duplicated()])

df = df.drop_duplicates()

print("\nDuplicate After Cleaning:")
print(df.duplicated().sum())
print("\nDatatype Before Fix:")
print(df.dtypes)
print("\nDatatype Before Fix:")
print(df.dtypes)


# Date fix
df["Date"] = pd.to_datetime(
    df["Date"],
    errors="coerce",
    dayfirst=True
)


# Quantity fix
df["Quantity"] = pd.to_numeric(
    df["Quantity"],
    errors="coerce"
)


# Unit Price fix
df["Unit_Price"] = pd.to_numeric(
    df["Unit_Price"],
    errors="coerce"
)


# Discount fix
df["Discount"] = (
    df["Discount"]
    .astype(str)
    .str.replace("%", "", regex=False)
)

df["Discount"] = pd.to_numeric(
    df["Discount"],
    errors="coerce"
)

df.loc[
    df["Discount"] > 1,
    "Discount"
] = (
    df.loc[
        df["Discount"] > 1,
        "Discount"
    ] / 100
)


print("\nDatatype After Fix:")
print(df.dtypes)
# Gross Sales
df["Gross_Sales"] = (
    df["Quantity"]
    * df["Unit_Price"]
)

# Net Sales
df["Net_Sales"] = (
    df["Gross_Sales"]
    * (1 - df["Discount"])
)

print("\nSales Calculation:")
print(
    df[
        [
            "Product",
            "Quantity",
            "Unit_Price",
            "Discount",
            "Gross_Sales",
            "Net_Sales"
        ]
    ].head()
)
print("\n===== BUSINESS ANALYSIS =====")

total_revenue = df["Net_Sales"].sum()
print("Total Revenue:", total_revenue)

product_sales = df.groupby("Product")["Net_Sales"].sum()
print("Best Product:", product_sales.idxmax())

category_sales = df.groupby("Category")["Net_Sales"].sum()
print("Best Category:", category_sales.idxmax())

region_sales = df.groupby("Region")["Net_Sales"].sum()
print("Best Region:", region_sales.idxmax())

average_order = df["Net_Sales"].mean()
print("Average Order Value:", average_order)
# ==========================================
# BUSINESS ANALYSIS + CHARTS + SAVE DATA
# ==========================================

print("\n===== BUSINESS ANALYSIS =====")


# 1. Total Revenue
total_revenue = df["Net_Sales"].sum()
print("Total Revenue:", round(total_revenue, 2))


# 2. Average Order Value
average_order = df["Net_Sales"].mean()
print("Average Order Value:", round(average_order, 2))


# 3. Product Wise Sales
product_sales = (
    df.groupby("Product")["Net_Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nProduct Sales:")
print(product_sales)

print("\nBest Product:")
print(product_sales.idxmax())


# 4. Category Wise Sales
category_sales = (
    df.groupby("Category")["Net_Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nCategory Sales:")
print(category_sales)

print("\nBest Category:")
print(category_sales.idxmax())


# 5. Region Wise Sales
region_sales = (
    df.groupby("Region")["Net_Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nRegion Sales:")
print(region_sales)

print("\nBest Region:")
print(region_sales.idxmax())


# 6. Month Wise Sales
df["Month"] = df["Date"].dt.to_period("M").astype(str)

monthly_sales = (
    df.groupby("Month")["Net_Sales"]
    .sum()
    .sort_index()
)

print("\nMonthly Sales:")
print(monthly_sales)

print("\nBest Month:")
print(monthly_sales.idxmax())


# 7. Most Used Payment Method
payment_count = df["Payment_Method"].value_counts()

print("\nPayment Methods:")
print(payment_count)

print("\nMost Used Payment Method:")
print(payment_count.idxmax())


# ==========================================
# CHARTS
# ==========================================


# 8. Product Sales Bar Chart
product_sales.plot(kind="bar")

plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Net Sales")
plt.tight_layout()

plt.savefig("images/product_sales.png")
plt.show()


# 9. Region Sales Bar Chart
region_sales.plot(kind="bar")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Net Sales")
plt.tight_layout()

plt.savefig("images/region_sales.png")
plt.show()


# 10. Monthly Sales Line Chart
monthly_sales.plot(
    kind="line",
    marker="o"
)

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Net Sales")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("images/monthly_sales.png")
plt.show()


# 11. Net Sales Histogram
df["Net_Sales"].plot(
    kind="hist",
    bins=20
)

plt.title("Net Sales Distribution")
plt.xlabel("Net Sales")
plt.tight_layout()

plt.savefig("images/sales_histogram.png")
plt.show()


# 12. Quantity vs Unit Price Scatter Plot
plt.scatter(
    df["Quantity"],
    df["Unit_Price"]
)

plt.title("Quantity vs Unit Price")
plt.xlabel("Quantity")
plt.ylabel("Unit Price")
plt.tight_layout()

plt.savefig("images/quantity_vs_price.png")
plt.show()


# ==========================================
# SAVE CLEANED DATA
# ==========================================

df.to_excel(
    "data/cleaned_sales_data.xlsx",
    index=False
)

print("\nCleaned Dataset Saved Successfully")


# ==========================================
# FINAL SUMMARY
# ==========================================

print("\n===== FINAL SUMMARY =====")

print("Total Revenue:", round(total_revenue, 2))
print("Average Order Value:", round(average_order, 2))
print("Best Product:", product_sales.idxmax())
print("Best Category:", category_sales.idxmax())
print("Best Region:", region_sales.idxmax())
print("Best Month:", monthly_sales.idxmax())
print("Most Used Payment Method:", payment_count.idxmax())