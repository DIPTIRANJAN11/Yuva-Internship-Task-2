#Yuva Internship - Task 2
#Topic: Variables and Data Types

print("==== STUDENT INFORMATION SYSTEM ====")
# Taking user input
name = input("Enter your name: ")
age = int(input("Enter your age: "))
course = input("Enter your course: ")
marks = float(input("Enter your marks: "))

# Displaying student details
print("\n===== STUDENT DETAILS =====")
print("Name:", name)
print("Age:", age)
print("Course:", course)
print("Marks:", marks)

# Checking data types
print("\n===== DATA TYPES =====")
print("Name:", type(name))
print("Age:", type(age))
print("Course:", type(course))
print("Marks:", type(marks))

# Checking pass or fail
if marks >= 40:
    print("\nResult: PASS")
else:
    print("\nResult: FAIL")

print("\nProgram executed successfully!")