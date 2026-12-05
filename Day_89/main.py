
import os


# Example 1: Get current working directory

current_directory = os.getcwd()

print("Current Directory:", current_directory)


# Example 2: Create a folder

folder_name = "Python_Practice"

if not os.path.exists(folder_name):
    os.mkdir(folder_name)
    print("Folder created successfully!")
else:
    print("Folder already exists!")


# Example 3: List files and folders

items = os.listdir(".")

print("\nFiles and Folders:")

for item in items:
    print(item)


# Example 4: Check whether a path exists

print("\nPath Exists:", os.path.exists(folder_name))


# Example 5: Check file or folder

print("Is Directory:", os.path.isdir(folder_name))


# Example 6: Create nested folders

os.makedirs("Projects/Python/Day89", exist_ok=True)

print("Nested folders created!")


# Example 7: Remove an empty folder

if os.path.exists("EmptyFolder"):
    os.rmdir("EmptyFolder")
    print("Empty folder removed!")
