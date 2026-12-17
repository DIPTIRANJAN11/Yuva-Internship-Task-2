# Program 7: Student Information Using Dictionary

print("===== STUDENT INFORMATION =====")

student = {
    "name": input("Enter name: "),
    "age": int(input("Enter age: ")),
    "course": input("Enter course: "),
    "college": input("Enter college name: ")
}

print("\nStudent Details:")

for key, value in student.items():
    print(key.capitalize(), ":", value)

# Add a new value
student["status"] = "Intern"

print("\nUpdated Student Information:")
print(student)