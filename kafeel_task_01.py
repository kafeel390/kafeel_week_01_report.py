# ==============================================================
# PART B: TASKS
# ==============================================================

# --------------------------------------------------------------
# Task 1: Variables and Data Types
# --------------------------------------------------------------

# Storing personal details in variables of different data types
student_name = "Kafeel"
student_age = 27
height_in_metres = 1.75
is_student = True

print(student_name, type(student_name))
print(student_age, type(student_age))
print(height_in_metres, type(height_in_metres))
print(is_student, type(is_student))


# --------------------------------------------------------------
# Task 2: Temperature Converter (Input and Typecasting)
# --------------------------------------------------------------

celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9 / 5) + 32
kelvin = celsius + 273.15

print(f"Fahrenheit: {fahrenheit}")
print(f"Kelvin: {kelvin}")


# --------------------------------------------------------------
# Task 3: Simple Calculator (Arithmetic Operators)
# --------------------------------------------------------------

first_number = float(input("Enter first number: "))
second_number = float(input("Enter second number: "))

print(f"Addition: {first_number + second_number}")
print(f"Subtraction: {first_number - second_number}")
print(f"Multiplication: {first_number * second_number}")
print(f"Division: {first_number / second_number}")
print(f"Floor division: {first_number // second_number}")
print(f"Modulus: {first_number % second_number}")
print(f"Power: {first_number ** second_number}")


# --------------------------------------------------------------
# Task 4: Savings Tracker (Assignment Operators)
# --------------------------------------------------------------

savings = 1000
print(f"Starting savings: {savings}")

savings += 500
print(f"After gift: {savings}")

savings -= 300
print(f"After buying books: {savings}")

savings *= 2
print(f"After doubling: {savings}")


# --------------------------------------------------------------
# Task 5: Scholarship Check (Comparison and Logical Operators)
# --------------------------------------------------------------

marks = int(input("Enter your marks: "))
attendance = int(input("Enter your attendance percentage: "))

marks_eligible = marks >= 80
attendance_eligible = attendance >= 75
qualifies = marks_eligible and attendance_eligible

print(f"Marks 80 or more: {marks_eligible}")
print(f"Attendance 75% or more: {attendance_eligible}")
print(f"Qualifies for scholarship: {qualifies}")