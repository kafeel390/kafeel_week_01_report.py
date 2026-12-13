# ==============================================================
# PART B: TASKS
# ==============================================================

# --------------------------------------------------------------
# Task 1: Name Formatter (String Methods)
# --------------------------------------------------------------

full_name = input("Enter your full name: ")

print(f"Uppercase: {full_name.upper()}")
print(f"Lowercase: {full_name.lower()}")
print(f"Title case: {full_name.title()}")
print(f"Total characters: {len(full_name)}")
print(f"Number of 'a': {full_name.count('a')}")


# --------------------------------------------------------------
# Task 2: Email Breakdown (Indexing and Slicing)
# --------------------------------------------------------------

email = input("Enter your email: ")
at_index = email.find("@")

first_char = email[0]
last_char = email[-1]
username = email[:at_index]
domain = email[at_index + 1:]
is_gmail = email.endswith("@gmail.com")

print(f"First character: {first_char}")
print(f"Last character: {last_char}")
print(f"Position of @: {at_index}")
print(f"Username: {username}")
print(f"Domain: {domain}")
print(f"Gmail address: {is_gmail}")


# --------------------------------------------------------------
# Task 3: Report Card (f-strings and Typecasting)
# --------------------------------------------------------------

name = input("Enter your name: ")
sub1 = float(input("Enter marks for Subject 1: "))
sub2 = float(input("Enter marks for Subject 2: "))
sub3 = float(input("Enter marks for Subject 3: "))

total = sub1 + sub2 + sub3
percentage = (total / 300) * 100

print("----- Report Card -----")
print(f"Name: {name}")
print(f"Total: {total} out of 300")
print(f"Percentage: {percentage:.2f}%")


# --------------------------------------------------------------
# Task 4: Grade Calculator (if, elif and else)
# --------------------------------------------------------------

marks = int(input("Enter your marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 85:
    print("Grade: A")
elif marks >= 70:
    print("Grade: B")
elif marks >= 55:
    print("Grade: C")
elif marks >= 40:
    print("Grade: D")
else:
    print("Grade: F")


# --------------------------------------------------------------
# Task 5: Login Checker (Nested Conditions)
# --------------------------------------------------------------

correct_username = "codestart"
correct_password = "python123"

username = input("Enter username: ").strip().lower()
password = input("Enter password: ")

if username == correct_username:
    if password == correct_password:
        print("Login successful. Welcome to CodeStart!")
    else:
        print("Incorrect password. Please try again.")
else:
    print("Username not found.")