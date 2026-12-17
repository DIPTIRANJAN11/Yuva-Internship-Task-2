# Program 4: Multiplication Table

print("===== MULTIPLICATION TABLE =====")

number = int(input("Enter a number: "))

for i in range(1, 11):
    print(number, "x", i, "=", number * i)

print("Table completed!")