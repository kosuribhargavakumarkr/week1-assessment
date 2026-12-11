
import pandas as pd

# Load employee data from CSV

df = pd.read_csv("employees.csv")


# Display employee data

print("Employee Data:")
print(df)


# 1. Display DataFrame information

print("\nDataFrame Information:")
df.info()


# 2. Display statistical summary

print("\nStatistical Summary:")
print(df.describe())


# 3. Select rows and columns using loc

print("\nUsing loc:")
print(df.loc[0:2, ["name", "department", "salary"]])


# 4. Select rows and columns using iloc

print("\nUsing iloc:")
print(df.iloc[0:3, 0:3])


# 5. Filter employees with salary above 50000

print("\nEmployees earning above 50000:")
high_salary = df[df["salary"] > 50000]
print(high_salary)


# 6. Filter employees from Chennai

print("\nEmployees from Chennai:")
chennai_employees = df[df["city"] == "Chennai"]
print(chennai_employees)
