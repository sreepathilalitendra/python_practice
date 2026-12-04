
import requests
import json


BASE_URL = "https://jsonplaceholder.typicode.com"


# Challenge 1: Retrieve one post

def get_single_post():
    url = f"{BASE_URL}/posts/1"

    response = requests.get(url, timeout=10)
    response.raise_for_status()

    post = response.json()

    print("Post ID:", post["id"])
    print("Title:", post["title"])


# Challenge 2: Retrieve all posts

def get_all_posts():
    url = f"{BASE_URL}/posts"

    response = requests.get(url, timeout=10)
    response.raise_for_status()

    posts = response.json()

    print("Total Posts:", len(posts))


# Challenge 3: Display first 10 post titles

def display_first_ten_titles():
    response = requests.get(
        f"{BASE_URL}/posts",
        timeout=10
    )

    response.raise_for_status()

    posts = response.json()

    for post in posts[:10]:
        print(post["id"], post["title"])


# Challenge 4: Retrieve posts by user ID

def get_user_posts(user_id):
    response = requests.get(
        f"{BASE_URL}/posts",
        params={"userId": user_id},
        timeout=10
    )

    response.raise_for_status()

    posts = response.json()

    for post in posts:
        print(post["id"], post["title"])


# Challenge 5 and 6: GitHub profile information

def get_github_profile(username):
    url = f"https://api.github.com/users/{username}"

    response = requests.get(url, timeout=10)
    response.raise_for_status()

    user = response.json()

    print("Username:", user["login"])
    print("Profile:", user["html_url"])


    print("Public Repositories:", user["public_repos"])
    print("Followers:", user["followers"])
    print("Following:", user["following"])


# Challenge 7: Handle 404 response

def handle_404():
    try:
        response = requests.get(
            f"{BASE_URL}/invalid-endpoint",
            timeout=10
        )

        response.raise_for_status()

    except requests.exceptions.HTTPError as error:
        print("HTTP Error:", error)


# Challenge 8: Handle connection timeout

def handle_timeout():
    try:
        response = requests.get(
            f"{BASE_URL}/posts",
            timeout=0.001
        )

        response.raise_for_status()

    except requests.exceptions.Timeout:
        print("Request timed out.")

    except requests.exceptions.RequestException as error:
        print("Request error:", error)


# Challenge 9: Save API response in JSON file

def save_posts_to_json():
    response = requests.get(
        f"{BASE_URL}/posts",
        timeout=10
    )

    response.raise_for_status()

    posts = response.json()

    with open("posts_data.json", "w", encoding="utf-8") as file:
        json.dump(posts, file, indent=4)

    print("Posts saved successfully!")


# Challenge 10: Mini External API Information Viewer

def api_information_viewer():
    print("\nExternal API Information Viewer")

    print("1. View one post")
    print("2. View all posts count")
    print("3. View first 10 titles")
    print("4. View user posts")
    print("5. View GitHub profile")
    print("6. Save posts to JSON")
    print("7. Exit")

    while True:

        choice = input("\nEnter your choice: ").strip()

        try:
            if choice == "1":
                get_single_post()

            elif choice == "2":
                get_all_posts()

            elif choice == "3":
                display_first_ten_titles()

            elif choice == "4":
                user_id = int(input("Enter user ID (1-10): "))

                if not 1 <= user_id <= 10:
                    print("Enter a user ID between 1 and 10.")
                    continue

                get_user_posts(user_id)

            elif choice == "5":
                username = input("Enter GitHub username: ").strip()

                if not username:
                    print("Username cannot be empty.")
                    continue

                get_github_profile(username)

            elif choice == "6":
                save_posts_to_json()

            elif choice == "7":
                print("Thank you for using the viewer!")
                break

            else:
                print("Invalid choice!")

        except requests.exceptions.Timeout:
            print("The API request timed out.")

        except requests.exceptions.HTTPError as error:
            print("HTTP Error:", error)

        except requests.exceptions.RequestException as error:
            print("API Connection Error:", error)

        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":

    print("DAY 88 - PYTHON API CHALLENGES")

    api_information_viewer()
