# Yuva Internship - Task 2
# Program 3: Student Grade Checker

print("===== STUDENT GRADE CHECKER =====")

name = input("Enter student name: ")
marks = float(input("Enter marks out of 100: "))

if marks < 0 or marks > 100:
    print("Invalid marks! Enter marks between 0 and 100.")

elif marks >= 90:
    print("Grade: A+")

elif marks >= 80:
    print("Grade: A")

elif marks >= 70:
    print("Grade: B")

elif marks >= 60:
    print("Grade: C")

elif marks >= 40:
    print("Grade: D")

else:
    print("Grade: F")
    print("Result: FAIL")

if 0 <= marks <= 100 and marks >= 40:
    print("Result: PASS")

print("\nStudent Name:", name)
print("Marks:", marks)
print("Program completed successfully!")