
import csv


# Example 1: Write data into CSV

students = [
    ["Name", "Course", "Marks"],
    ["Lalitendra", "CSE", 85],
    ["Rahul", "Python", 90],
    ["Arjun", "Java", 78]
]

with open("students.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerows(students)

print("CSV file created successfully!")


# Example 2: Read CSV file

with open("students.csv", "r", newline="", encoding="utf-8") as file:

    reader = csv.reader(file)

    print("\nStudent Records:")

    for row in reader:
        print(row)


# Example 3: Append a new record

with open("students.csv", "a", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow(["Kiran", "Java", 88])

print("\nNew student added!")


# Example 4: Read using DictReader

with open("students.csv", "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    print("\nStudent Details:")

    for student in reader:

        print(
            student["Name"],
            student["Course"],
            student["Marks"]
        )
