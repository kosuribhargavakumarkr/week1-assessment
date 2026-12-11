
# Task 1: Python Core, OOP and Errors


# Requirement 1: Bonus calculation using *args and **kwargs

def bonus(salary, rate=0.1, *extras, **options):
    total_bonus = salary * rate + sum(extras)

    if "cap" in options:
        total_bonus = min(total_bonus, options["cap"])

    return total_bonus


result = bonus(50000, 0.1, 1000, 500, cap=6000)
print("Bonus amount:", result)


# Requirement 2 and 3: Employee class and custom exception

class InvalidSalaryError(Exception):
    pass


class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"


# Manager class inherits from Employee

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (
            f"Manager: {self.name}, "
            f"Salary: {self.salary}, "
            f"Team Size: {self.team_size}"
        )


# Creating employee and manager objects

employee = Employee("Arun", 30000)
manager = Manager("Priya", 60000, 5)

print("\nEmployee details:", employee.get_details())
print("Annual salary:", employee.annual_salary())

print("\nManager details:", manager.get_details())
print("Manager annual salary:", manager.annual_salary())


# Handling invalid salary using try, except and finally

try:
    invalid_employee = Employee("Rahul", -500)

except InvalidSalaryError as error:
    print("\nError:", error)

finally:
    print("Transaction finished")


# Employee data for list comprehension, map and filter

employees = [
    {"name": "Arun", "salary": 30000, "city": "Chennai"},
    {"name": "Priya", "salary": 45000, "city": "Chennai"},
    {"name": "Rahul", "salary": 60000, "city": "Bangalore"},
    {"name": "Divya", "salary": 75000, "city": "Chennai"},
    {"name": "Karthik", "salary": 90000, "city": "Mumbai"},
    {"name": "Meena", "salary": 52000, "city": "Bangalore"},
    {"name": "Suresh", "salary": 68000, "city": "Chennai"},
    {"name": "Anitha", "salary": 48000, "city": "Mumbai"}
]


# Requirement 4: List comprehension

high_earners = [
    employee["name"]
    for employee in employees
    if employee["salary"] > 50000
]

print("\nAbove 50000:", high_earners)


# Using map and lambda to add 10% salary raise

updated_salaries = list(
    map(lambda employee: round(employee["salary"] * 1.10, 2), employees)
)

print("Salaries after 10% raise:", updated_salaries)


# Using filter to keep Chennai employees

chennai_employees = list(
    filter(lambda employee: employee["city"] == "Chennai", employees)
)

chennai_names = [employee["name"] for employee in chennai_employees]

print("Chennai:", chennai_names)


# Requirement 5: For loop using continue and break

print("\nEmployee salary checking:")

for employee in employees:
    salary = employee["salary"]

    if salary == 0:
        continue

    print(employee["name"], "-", salary)

    if salary > 85000:
        print("Salary crossed 85000. Stopping the loop.")
        break
