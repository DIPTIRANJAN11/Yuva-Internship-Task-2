# Program 9: File Handling

print("===== STUDENT RECORD SYSTEM =====")

name = input("Enter student name: ")
course = input("Enter course: ")
marks = input("Enter marks: ")

with open("student_records.txt", "a") as file:
    file.write("Name: " + name + "\n")
    file.write("Course: " + course + "\n")
    file.write("Marks: " + marks + "\n")
    file.write("--------------------\n")

print("Student record saved successfully!")

# Reading the file
print("\n===== SAVED RECORDS =====")

with open("student_records.txt", "r") as file:
    content = file.read()
    print(content)