import requests

def fetch_users():
    url = "https://jsonplaceholder.typicode.com/users"

    try:
        response = requests.get(url)

        if response.status_code != 200:
            print(f"Error: Failed to fetch data. Status code: {response.status_code}")
            return

        users = response.json()

        if not users:
            print("Error: No users found in API response.")
            return

        for index, user in enumerate(users, start=1):
            name = user.get("name")
            username = user.get("username")
            email = user.get("email")
            city = user.get("address", {}).get("city")

            print(f"User {index}:")
            print(f"Name: {name}")
            print(f"Username: {username}")
            print(f"Email: {email}")
            print(f"City: {city}")
            print("-" * 30)

        print("\nUsers whose city starts with 'S':")
        print("--------------------------------")

        for user in users:
            city = user.get("address", {}).get("city", "")
            if city.startswith("S"):
                print(f"{user['name']} - {city}")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    fetch_users()
