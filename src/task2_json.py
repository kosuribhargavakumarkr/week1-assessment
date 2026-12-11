
import requests
import json


url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()

    users = response.json()

    # Extract selected fields from nested JSON
    user_details = []

    for user in users:
        address = user.get("address", {})

        details = {
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": address.get("city")
        }

        user_details.append(details)

    # Save extracted data into users.json
    with open("users.json", "w") as file:
        json.dump(user_details, file, indent=4)

    print("Total users:", len(user_details))
    print("Nested JSON data saved successfully")

except requests.exceptions.Timeout:
    print("Error: API request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Unable to connect to the server")

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)
