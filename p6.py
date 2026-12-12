def register():
    print("--- SIGNUP ---")
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    password = input("Create your password: ")
    print("\nYou have signed up successfully!")
    print("Please login again.")

    return name, age, password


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

def main():
    print("Welcome to Registration System")
    name, age, password = register()
    login(name, password)
    print("Login Sucessfull")  
main()
