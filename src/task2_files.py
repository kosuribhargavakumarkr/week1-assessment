
import csv
import json


# Read employee records from CSV

employees = []

with open("employees.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])

        employees.append(row)


print("Rows read:", len(employees))


# Write all employee records to JSON

with open("employees.json", "w") as file:
    json.dump(employees, file, indent=4)

print("employees.json created successfully")


# Select employees earning above 50000

high_earners = [
    employee for employee in employees
    if employee["salary"] > 50000
]


# Write high earners to CSV

with open("high_earners.csv", "w", newline="") as file:
    fieldnames = ["id", "name", "department", "salary", "city"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(high_earners)


print("High earners:", len(high_earners))
print("high_earners.csv created successfully")


import requests


# Get users from the API

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=5)

    response.raise_for_status()

    users = response.json()

    print("First 3 users:")

    for user in users[:3]:
        print(
            user["id"],
            "-",
            user["name"],
            "-",
            user["email"]
        )

except requests.exceptions.Timeout:
    print("Error: API request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Unable to connect to the server")

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)


# Check 404 error for users/9999

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        response.raise_for_status()
        print("User found:", response.json())

except requests.exceptions.Timeout:
    print("Error: API request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Unable to connect to the server")

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)
