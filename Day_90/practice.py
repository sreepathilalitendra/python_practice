
import csv
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment


# Project files

CSV_FILE = Path("challenge_students.csv")
EXCEL_FILE = Path("challenge_students.xlsx")


# Sample student records

students = [
    {"Name": "Lalitendra", "Course": "CSE", "Marks": 85},
    {"Name": "Rahul", "Course": "Python", "Marks": 90},
    {"Name": "Arjun", "Course": "Java", "Marks": 78},
    {"Name": "Kiran", "Course": "CSE", "Marks": 88},
    {"Name": "Suresh", "Course": "Python", "Marks": 92},
    {"Name": "Ravi", "Course": "Java", "Marks": 76},
    {"Name": "Vikram", "Course": "CSE", "Marks": 81},
    {"Name": "Manoj", "Course": "Python", "Marks": 95},
    {"Name": "Ajay", "Course": "Java", "Marks": 72},
    {"Name": "Naveen", "Course": "CSE", "Marks": 89}
]


# Challenge 1: Create CSV containing 10 students

def create_csv():

    with open(
        CSV_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=["Name", "Course", "Marks"]
        )

        writer.writeheader()
        writer.writerows(students)

    print("CSV file created with 10 students!")


# Challenge 2: Read and display CSV records

def display_students():

    if not CSV_FILE.exists():
        print("CSV file not found!")
        return

    with open(
        CSV_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        print("\nStudent Records:")

        for student in reader:
            print(
                student["Name"],
                student["Course"],
                student["Marks"]
            )


# Challenge 3: Add a new student

def add_student():

    name = input("Enter student name: ").strip()
    course = input("Enter course: ").strip()

    try:
        marks = int(input("Enter marks (0-100): "))

        if not name or not course:
            print("Name and course cannot be empty.")
            return

        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100.")
            return

        with open(
            CSV_FILE,
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=["Name", "Course", "Marks"]
            )

            writer.writerow({
                "Name": name,
                "Course": course,
                "Marks": marks
            })

        print("Student added successfully!")

    except ValueError:
        print("Enter marks as a valid number.")


# Challenge 4: Calculate average marks

def calculate_average():

    if not CSV_FILE.exists():
        print("Create the CSV file first!")
        return

    with open(
        CSV_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        records = list(reader)

    if not records:
        print("No student records found.")
        return

    total = sum(int(student["Marks"]) for student in records)

    average = total / len(records)

    print("Total Students:", len(records))
    print("Total Marks:", total)
    print("Average Marks:", round(average, 2))


# Challenge 5: Find highest marks

def find_topper():

    if not CSV_FILE.exists():
        print("Create the CSV file first!")
        return

    with open(
        CSV_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        records = list(csv.DictReader(file))

    if not records:
        print("No student records found.")
        return

    topper = max(
        records,
        key=lambda student: int(student["Marks"])
    )

    print("\nTopper Details:")
    print("Name:", topper["Name"])
    print("Course:", topper["Course"])
    print("Marks:", topper["Marks"])


# Challenge 6: Create Excel with three worksheets

def create_excel():

    workbook = Workbook()

    students_sheet = workbook.active
    students_sheet.title = "Students"

    marks_sheet = workbook.create_sheet("Marks")

    courses_sheet = workbook.create_sheet("Courses")

    students_sheet.append(["Name", "Course", "Marks"])

    for student in students:
        students_sheet.append([
            student["Name"],
            student["Course"],
            student["Marks"]
        ])

    marks_sheet.append(["Name", "Marks"])

    for student in students:
        marks_sheet.append([
            student["Name"],
            student["Marks"]
        ])

    courses_sheet.append(["Course"])

    unique_courses = sorted({
        student["Course"] for student in students
    })

    for course in unique_courses:
        courses_sheet.append([course])

    workbook.save(EXCEL_FILE)

    print("Excel workbook created with 3 worksheets!")


# Challenge 7: Insert student records into Excel

def insert_excel_records():

    if not EXCEL_FILE.exists():
        create_excel()

    workbook = load_workbook(EXCEL_FILE)

    sheet = workbook["Students"]

    existing_names = {
        sheet.cell(row=row, column=1).value
        for row in range(2, sheet.max_row + 1)
    }

    for student in students:

        if student["Name"] not in existing_names:
            sheet.append([
                student["Name"],
                student["Course"],
                student["Marks"]
            ])

    workbook.save(EXCEL_FILE)

    print("Excel student records updated!")


# Challenge 8: Update student marks in Excel

def update_excel_marks():

    if not EXCEL_FILE.exists():
        print("Create the Excel workbook first!")
        return

    name = input("Enter student name: ").strip()

    try:
        new_marks = int(input("Enter new marks (0-100): "))

        if not 0 <= new_marks <= 100:
            print("Marks must be between 0 and 100.")
            return

    except ValueError:
        print("Enter a valid number.")
        return

    workbook = load_workbook(EXCEL_FILE)

    sheet = workbook["Students"]

    for row in range(2, sheet.max_row + 1):

        if sheet.cell(row=row, column=1).value == name:

            sheet.cell(row=row, column=3).value = new_marks

            workbook.save(EXCEL_FILE)

            print("Student marks updated!")
            return

    print("Student not found!")


# Challenge 9: Format Excel headings and columns

def format_excel():

    if not EXCEL_FILE.exists():
        print("Create the Excel workbook first!")
        return

    workbook = load_workbook(EXCEL_FILE)

    for sheet in workbook.worksheets:

        for cell in sheet[1]:

            cell.font = Font(
                bold=True,
                color="FFFFFF"
            )

            cell.fill = PatternFill(
                start_color="1F4E78",
                end_color="1F4E78",
                fill_type="solid"
            )

            cell.alignment = Alignment(
                horizontal="center"
            )

        for column_cells in sheet.columns:

            column_letter = column_cells[0].column_letter

            max_length = max(
                len(str(cell.value or ""))
                for cell in column_cells
            )

            sheet.column_dimensions[column_letter].width = max_length + 4

    workbook.save(EXCEL_FILE)

    print("Excel formatting completed!")


# Challenge 10: Student Marks Management System

def student_marks_system():

    while True:

        print("\nSTUDENT MARKS MANAGEMENT SYSTEM")

        print("1. Create CSV")
        print("2. Display Students")
        print("3. Add Student")
        print("4. Calculate Average")
        print("5. Find Topper")
        print("6. Create Excel Workbook")
        print("7. Insert Excel Records")
        print("8. Update Excel Marks")
        print("9. Format Excel")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        try:

            if choice == "1":
                create_csv()

            elif choice == "2":
                display_students()

            elif choice == "3":
                add_student()

            elif choice == "4":
                calculate_average()

            elif choice == "5":
                find_topper()

            elif choice == "6":
                create_excel()

            elif choice == "7":
                insert_excel_records()

            elif choice == "8":
                update_excel_marks()

            elif choice == "9":
                format_excel()

            elif choice == "0":
                print("Thank you for using the system!")
                break

            else:
                print("Invalid choice!")

        except PermissionError:
            print("Close the Excel file before modifying it.")

        except (OSError, csv.Error) as error:
            print("File operation error:", error)


if __name__ == "__main__":
    student_marks_system()
