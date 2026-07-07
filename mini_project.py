import pandas as pd
import numpy as np

# Generate Synthetic Retail Data
np.random.seed(42)
records = 15
data = {
    "Transaction_ID": range(1001, 1016),
    "Product": ["Laptop", "Shirt", "Book", "Laptop", "Chair", "Book", "Laptop", "Shirt", "Chair", "Book", "Laptop", "Shirt", "Book", "Chair", "Laptop"],
    "Units_Sold": [2, 1, 5, np.nan, 2, 1, np.nan, 4, 1, 2, 3, np.nan, 1, 2, 5], # Contains missing elements (NaN)
    "Unit_Price": [1200, 25, 15, 1200, 45, 15, 1200, 25, 45, 15, 1200, 25, 15, 45, 1200]
}
df = pd.DataFrame(data)

print("=== Mini Project: Exploratory Data Analysis ===")
print("Original Dataset:\n", df)

print("\n=== Identifying Missing Data Rows ===")
# Scan and print exactly which row indices have missing values using your loop structure
missing_count = 0
print('Missing data found at row indices: ', end='')

for i in range(15):
    if pd.isna(df.loc[i, "Units_Sold"]):
        for j in range(missing_count):
            if j == 0:
                print(', ', end='')
        print(i, end='')
        missing_count = 1 + missing_count
print()
print('Total missing values found:', missing_count)

# Clean missing values by filling with median
median_units = df["Units_Sold"].median()
df["Units_Sold"].fillna(median_units, inplace=True)
print(f"\nMissing values cleaned! Imputed with median value: {median_units}")

# Calculate Total Revenue
df["Total_Revenue"] = df["Units_Sold"] * df["Unit_Price"]

print("\n=== Summary Statistics ===")
print(df.describe())

print("\n=== Total Revenue by Product Category ===")
category_revenue = df.groupby("Product")["Total_Revenue"].sum().sort_values(ascending=False)
print(category_revenue)

# Save Cleaned File
df.to_csv("cleaned_sales_data.csv", index=False)
print("\nDataset successfully exported to 'cleaned_sales_data.csv'!")