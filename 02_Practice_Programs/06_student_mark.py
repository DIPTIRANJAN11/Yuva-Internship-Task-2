# Program 6: Lists and Tuples

print("===== STUDENT MARKS SYSTEM =====")

marks = []

for i in range(5):
    score = float(input("Enter marks: "))
    marks.append(score)

print("\nAll Marks:", marks)
print("Highest Marks:", max(marks))
print("Lowest Marks:", min(marks))
print("Average Marks:", sum(marks) / len(marks))

# Converting list into tuple
marks_tuple = tuple(marks)

print("Marks as Tuple:", marks_tuple)