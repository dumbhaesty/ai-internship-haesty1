import pandas as pd

print("=== 1. Series & DataFrame Creation ===")
# Creating DataFrames
data1 = {
    "Emp_ID": [101, 102, 103, 104, 105, 106],
    "Name": ["Farah", "Ayesha", "Haesum", "Hassan", "Ali", "Zain"],
    "Department": ["HR", "Engineering", "Engineering", "Marketing", "Engineering", "HR"],
    "Salary": [55000, 85000, 90000, 60000, 82000, 50000]
}
df1 = pd.DataFrame(data1)
print(df1)

print("\n=== 2. Indexing & Custom Filtering ===")
# Using your exact loop index checking style to filter rows manually matching 'Engineering'
matching_indices = []
count = 0

for i in range(6):
    if df1.loc[i, "Department"] == "Engineering":
        matching_indices.append(i)
        count = 1 + count

print('Engineering department found at row indices: ', end='')
for i in range(len(matching_indices)):
    for j in range(i):
        if j == 0:
            print(', ', end='')
    print(matching_indices[i], end='')
print()

# Filtered DataFrame display
engineers_df = df1.loc[matching_indices]
print("\nFiltered Engineering DataFrame:\n", engineers_df)

print("\n=== 3. Groupby & Aggregation ===")
avg_salary = df1.groupby("Department")["Salary"].mean().reset_index()
print(avg_salary)

print("\n=== 4. Merging DataFrames ===")
data2 = {
    "Emp_ID": [101, 102, 103, 104],
    "Project": ["Fire Detection", "AI Models", "IoT Systems", "Web App"]
}
df2 = pd.DataFrame(data2)
merged_df = pd.merge(df1, df2, on="Emp_ID", how="inner")
print(merged_df)