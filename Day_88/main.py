
import requests


# Example 1: API endpoint

url = "https://jsonplaceholder.typicode.com/posts/1"


# Example 2: Send GET request

try:
    response = requests.get(url, timeout=10)

    response.raise_for_status()

    data = response.json()

    print("API Connection Successful!")
    print("Post ID:", data["id"])
    print("User ID:", data["userId"])
    print("Title:", data["title"])
    print("Body:", data["body"])

except requests.exceptions.Timeout:
    print("Request timed out.")

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)

except requests.exceptions.RequestException as error:
    print("Connection Error:", error)
