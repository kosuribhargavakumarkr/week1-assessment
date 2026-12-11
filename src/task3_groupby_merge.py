
import pandas as pd

# Load employee and department data
employees = pd.read_csv("employees.csv")
departments = pd.read_csv("departments.csv")

# Department-wise analysis
department_summary = employees.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
)

print("Department Summary:")
print(department_summary)

# Inner Join
inner_join = pd.merge(employees, departments, on="department", how="inner")
print("\nInner Join:")
print(inner_join)

# Left Join
left_join = pd.merge(employees, departments, on="department", how="left")
print("\nLeft Join:")
print(left_join)

# Outer Join
outer_join = pd.merge(employees, departments, on="department", how="outer")
print("\nOuter Join:")
print(outer_join)

# Find departments without employees
department_counts = outer_join.groupby("department")["id"].count()
empty_departments = department_counts[department_counts == 0]

print("\nDepartments with No Employees:")
print(empty_departments)
