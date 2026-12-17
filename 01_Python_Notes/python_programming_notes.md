# Python Programming Notes

A structured reference guide covering core Python concepts with explanations and practical examples.

---

## 1. Variables and Data Types

A **variable** is a named container used to store data in memory. Python is **dynamically typed**, so you do not need to declare a variable's type explicitly.

### Core Data Types
- **`int`**: Whole numbers (`10`, `-5`, `0`)
- **`float`**: Decimal numbers (`3.14`, `-0.5`)
- **`str`**: Text enclosed in single or double quotes (`"Hello"`, `'Python'`)
- **`bool`**: Logical values (`True`, `False`)

### Example
```python
name = "Aarav"       # str
age = 21             # int
cgpa = 8.75          # float
is_student = True    # bool

print(type(name))        # <class 'str'>
print(type(age))         # <class 'int'>
print(type(cgpa))        # <class 'float'>
print(type(is_student))  # <class 'bool'>
```

---

## 2. Operators

Operators perform operations on variables and values.

### Common Categories
1. **Arithmetic**: `+`, `-`, `*`, `/`, `//` (floor division), `%` (modulus), `**` (exponent)
2. **Comparison**: `==`, `!=`, `>`, `<`, `>=`, `<=`
3. **Logical**: `and`, `or`, `not`
4. **Assignment**: `=`, `+=`, `-=`, `*=`

### Example
```python
a, b = 10, 3

# Arithmetic
print(a + b)   # 13
print(a / b)   # 3.3333...
print(a // b)  # 3
print(a % b)   # 1
print(a ** b)  # 1000

# Comparison & Logical
print(a > b and b > 0)  # True
print(a == 5 or b == 3) # True
```

---

## 3. Conditional Statements

Conditional statements (`if`, `elif`, `else`) let a program make decisions based on whether conditions evaluate to `True` or `False`.

### Example
```python
marks = 82

if marks >= 90:
    grade = "A+"
elif marks >= 75:
    grade = "A"
elif marks >= 50:
    grade = "B"
else:
    grade = "F"

print(f"Grade: {grade}")  # Output: Grade: A
```

---

## 4. Loops

Loops execute a block of code repeatedly.

- **`for` loop**: Iterates over a sequence (like a list, string, or `range()`).
- **`while` loop**: Repeats as long as a condition remains `True`.
- **`break`** exits the loop early; **`continue`** skips to the next iteration.

### Example
```python
# for loop
for i in range(1, 6):
    if i == 3:
        continue  # skip 3
    print(i, end=" ")  # Output: 1 2 4 5

print()

# while loop
count = 3
while count > 0:
    print(f"Countdown: {count}")
    count -= 1
```

---

## 5. Functions

A **function** is a reusable block of code defined with the `def` keyword. Functions help organize code and avoid repetition.

### Example
```python
def greet(name, role="Student"):
    return f"Hello, {name}! Role: {role}"

print(greet("Priya"))             # Hello, Priya! Role: Student
print(greet("Rohan", "Intern"))   # Hello, Rohan! Role: Intern

def add(x, y):
    return x + y

result = add(15, 25)
print("Sum:", result)             # Sum: 40
```

---

## 6. Lists and Tuples

Both store ordered collections of items, but they differ in **mutability**:
- **List (`[]`)**: Mutable (items can be added, changed, or removed).
- **Tuple (`()`)**: Immutable (cannot be modified after creation).

### Example
```python
# List (mutable)
fruits = ["apple", "banana", "cherry"]
fruits.append("mango")
fruits[1] = "blueberry"
print(fruits)  # ['apple', 'blueberry', 'cherry', 'mango']

# Tuple (immutable)
coordinates = (20.2961, 85.8245)
print(coordinates[0])  # 20.2961
# coordinates[0] = 21.0  # Raises TypeError
```

---

## 7. Dictionaries

A **dictionary** (`{}`) stores data in **key-value pairs**. Keys must be unique and immutable; values can be of any type.

### Example
```python
student = {
    "name": "Diptiranjan",
    "age": 22,
    "course": "Python"
}

# Accessing values
print(student["name"])          # Diptiranjan
print(student.get("city", "N/A"))  # N/A (safe lookup)

# Adding & updating
student["age"] = 23
student["city"] = "Bhubaneswar"

# Iterating over key-value pairs
for key, value in student.items():
    print(f"{key}: {value}")
```

---

## 8. String Operations

Strings are immutable sequences of characters with many built-in methods for formatting, searching, and slicing.

### Example
```python
text = "  Python Programming  "

print(text.strip())                  # "Python Programming"
print(text.strip().lower())          # "python programming"
print(text.strip().upper())          # "PYTHON PROGRAMMING"
print(text.replace("Python", "Core"))# "  Core Programming  "
print(text.strip().split())          # ['Python', 'Programming']

# Slicing
word = "Python"
print(word[0:3])   # Pyt
print(word[::-1])  # nohtyP (reversed)
```

---

## 9. File Handling

Python uses the built-in `open()` function to read and write files. Using a `with` statement automatically closes the file when done.

### Common Modes
- `'r'` — Read (default)
- `'w'` — Write (creates a new file or overwrites existing content)
- `'a'` — Append (adds content to the end of the file)

### Example
```python
# Writing to a file
with open("sample.txt", "w") as file:
    file.write("Hello, File Handling!\n")
    file.write("Second line of text.\n")

# Appending to a file
with open("sample.txt", "a") as file:
    file.write("Appended line.\n")

# Reading from a file
with open("sample.txt", "r") as file:
    content = file.read()
    print(content)
```

---

## 10. Exception Handling

Exception handling prevents a program from crashing when runtime errors occur. It uses `try`, `except`, `else`, and `finally` blocks.

### Example
```python
try:
    num = int(input("Enter a divisor: "))
    result = 100 / num
except ValueError:
    print("Invalid input! Please enter a valid integer.")
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
else:
    print(f"Result: {result}")
finally:
    print("Execution finished.")
```