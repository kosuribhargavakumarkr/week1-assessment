
import pandas as pd

# Load employee data
df = pd.read_csv("employees.csv")

print("Original Employee Data:")
print(df)

# Add two missing salary values
df.loc[1, "salary"] = None
df.loc[4, "salary"] = None

# Add one duplicate employee row
df = pd.concat([df, df.iloc[[0]]], ignore_index=True)

print("\nData Before Cleaning:")
print(df)

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing salaries with median salary
median_salary = df["salary"].median()
df["salary"] = df["salary"].fillna(median_salary)

# Correct data types
df["id"] = df["id"].astype(int)
df["salary"] = df["salary"].astype(int)

print("\nData After Cleaning:")
print(df)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())

print("\nData Types:")
print(df.dtypes)
