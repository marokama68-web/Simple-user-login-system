users = []

def register_user():
    username = input("Enter username: ")
    password = input("Enter password: ")
    users.append({"username": username, "password": password})
    print("User registered successfully")

def login_user():
    username = input("Enter username: ")
    password = input("Enter password: ")
    for user in users:
        if user["username"] == username and user["password"] == password:
            print("Login successful")
            return
    print("Invalid username or password")

def view_users():
    if not users:
        print("No users registered")
    else:
        for user in users:
            print("Username:", user["username"])

def main():
    while True:
        print("1. Register User")
        print("2. Login User")
        print("3. View Users")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            register_user()
        elif choice == "2":
            login_user()
        elif choice == "3":
            view_users()
        elif choice == "4":
            break
        else:
            print("Invalid option")

main()
