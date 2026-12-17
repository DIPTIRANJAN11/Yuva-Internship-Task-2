# Mini Project 2: Student Grade Management System

students = []

print("===== STUDENT GRADE MANAGEMENT =====")

number = int(input("How many students? "))

for i in range(number):
    print("\nStudent", i + 1)

    name = input("Enter name: ")
    marks = float(input("Enter marks out of 100: "))

    if marks < 0 or marks > 100:
        print("Invalid marks. Record skipped.")
        continue

    if marks >= 90:
        grade = "A+"
    elif marks >= 80:
        grade = "A"
    elif marks >= 70:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    elif marks >= 40:
        grade = "D"
    else:
        grade = "F"

    students.append({
        "name": name,
        "marks": marks,
        "grade": grade
    })

print("\n===== STUDENT RESULTS =====")

for student in students:
    print("Name:", student["name"])
    print("Marks:", student["marks"])
    print("Grade:", student["grade"])
    print("-------------------")