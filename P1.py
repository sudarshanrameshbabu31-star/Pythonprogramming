# Input: get values from the user
name = input("Enter your name: ")
age = int(input("Enter your age: "))
salary = float(input("Enter your salary: "))

# Calculation
next_year_age = age + 1

# Output: display values
print("Name:", name)
print("Age:", age)
print("Salary:", salary)
print(f"Next year, you will be {next_year_age} years old.")

# Check data types
print(type(name))
print(type(age))
print(type(salary))


# Register Function
def register():
    print("\n--- SIGNUP ---")

    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    password = input("Create your password: ")

    print("\nYou have signed up successfully!")
    print("Please login again.")

    return name, age, password


# Login Function
def login(name, password):
    print("\n--- LOGIN ---")

    while True:
        username = input("Enter your name: ")
        user_password = input("Enter your password: ")

        if username == name and user_password == password:
            print("\nLogin successful!")
            print("Welcome", name)
            break

        else:
            print("\nName or password mismatch!")
            print("Please try again.\n")


# Main Function
def main():
    print("Welcome to Python Registration System")

    name, age, password = register()

    login(name, password)

    print("\nYour Details:")
    print("Name:", name)
    print("Age:", age)


# Calling Main Function
main()
