
import os
import shutil
from pathlib import Path


# Practice directory
BASE_FOLDER = Path("Day89_Practice")


# Create practice directory
BASE_FOLDER.mkdir(exist_ok=True)


# Challenge 1: Display current working directory

def show_current_directory():
    print("Current Directory:", os.getcwd())


# Challenge 2: Create five folders

def create_five_folders():
    for number in range(1, 6):
        folder = BASE_FOLDER / f"Folder_{number}"
        folder.mkdir(exist_ok=True)

        print("Created:", folder)


# Challenge 3: List all TXT files

def list_text_files():
    print("\nText Files:")

    for file in BASE_FOLDER.glob("*.txt"):
        print(file.name)


# Challenge 4: Create a text file and write content

def create_text_file():
    file_path = BASE_FOLDER / "notes.txt"

    file_path.write_text(
        "Learning Python File Automation.\n"
        "Practising file handling and pathlib.",
        encoding="utf-8"
    )

    print("Text file created!")


# Challenge 5: Read content from a text file

def read_text_file():
    file_path = BASE_FOLDER / "notes.txt"

    if file_path.exists():
        content = file_path.read_text(encoding="utf-8")

        print("\nFile Content:")
        print(content)

    else:
        print("File not found!")


# Challenge 6: Rename a file

def rename_file():
    old_file = BASE_FOLDER / "notes.txt"
    new_file = BASE_FOLDER / "python_notes.txt"

    if old_file.exists() and not new_file.exists():
        old_file.rename(new_file)

        print("File renamed successfully!")

    elif new_file.exists():
        print("Renamed file already exists.")

    else:
        print("Original file not found!")


# Challenge 7: Copy a file into a backup folder

def copy_file():
    source = BASE_FOLDER / "python_notes.txt"

    backup_folder = BASE_FOLDER / "Backup"
    backup_folder.mkdir(exist_ok=True)

    destination = backup_folder / source.name

    if source.exists() and not destination.exists():
        shutil.copy2(source, destination)

        print("File copied successfully!")

    elif destination.exists():
        print("Backup already exists.")

    else:
        print("Source file not found!")


# Challenge 8: Count files in a directory

def count_files():
    files = [
        item for item in BASE_FOLDER.iterdir()
        if item.is_file()
    ]

    print("Total Files:", len(files))


# Challenge 9: Search for Python files using glob()

def search_python_files():
    print("\nPython Files:")

    for file in BASE_FOLDER.glob("*.py"):
        print(file.name)


# Challenge 10: Mini File Organizer

def organize_files():
    categories = {
        ".jpg": "Images",
        ".jpeg": "Images",
        ".png": "Images",
        ".pdf": "Documents",
        ".txt": "Text_Files",
        ".py": "Python_Files",
        ".zip": "Archives",
        ".csv": "Data_Files"
    }

    print("\nOrganizing practice files...")

    for file_path in BASE_FOLDER.iterdir():

        if not file_path.is_file():
            continue

        category = categories.get(
            file_path.suffix.lower(),
            "Others"
        )

        destination_folder = BASE_FOLDER / category
        destination_folder.mkdir(exist_ok=True)

        destination = destination_folder / file_path.name

        if destination.exists():
            print("Skipped:", file_path.name)
            continue

        shutil.move(
            str(file_path),
            str(destination)
        )

        print(
            "Moved:",
            file_path.name,
            "->",
            category
        )

    print("File organization completed!")


# Main menu

def main():

    while True:

        print("\nDAY 89 - FILE AUTOMATION CHALLENGES")

        print("1. Current Directory")
        print("2. Create Five Folders")
        print("3. List TXT Files")
        print("4. Create Text File")
        print("5. Read Text File")
        print("6. Rename File")
        print("7. Copy File")
        print("8. Count Files")
        print("9. Search Python Files")
        print("10. Organize Files")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            show_current_directory()

        elif choice == "2":
            create_five_folders()

        elif choice == "3":
            list_text_files()

        elif choice == "4":
            create_text_file()

        elif choice == "5":
            read_text_file()

        elif choice == "6":
            rename_file()

        elif choice == "7":
            copy_file()

        elif choice == "8":
            count_files()

        elif choice == "9":
            search_python_files()

        elif choice == "10":
            organize_files()

        elif choice == "0":
            print("Thank you for practising Python!")
            break

        else:
            print("Invalid choice. Try again!")


if __name__ == "__main__":
    main()
