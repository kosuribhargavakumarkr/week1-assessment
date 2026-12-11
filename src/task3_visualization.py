
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")

# 1. Bar Chart - Average salary by department
average_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))
plt.bar(average_salary.index, average_salary.values, label="Average Salary")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()
plt.savefig("bar_chart.png")
plt.show()

# 2. Histogram - Employee salary distribution
plt.figure(figsize=(8, 5))
plt.hist(df["salary"], bins=5, label="Employee Salary")
plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.legend()
plt.savefig("histogram.png")
plt.show()

# 3. Scatter Plot - Salary vs Employee ID
plt.figure(figsize=(8, 5))
plt.scatter(df["id"], df["salary"], label="Employees")
plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.savefig("scatter_plot.png")
plt.show()

# 4. Line Chart - Salary by Employee
plt.figure(figsize=(8, 5))
plt.plot(df["name"], df["salary"], marker="o", label="Salary")
plt.title("Employee Salary Comparison")
plt.xlabel("Employee Name")
plt.ylabel("Salary")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("line_chart.png")
plt.show()

print("All four charts saved successfully!")
