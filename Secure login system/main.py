import json
import os
from getpass import getpass

import bcrypt


class SecureLoginSystem:

    def __init__(self):
        project_folder = os.path.dirname(os.path.abspath(__file__))
        self.file_name = os.path.join(project_folder, "users.json")
        self.users = self.load_users()

    def load_users(self):
        if not os.path.exists(self.file_name):
            return {}

        try:
            with open(self.file_name, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            raise SystemExit("users.json is damaged. Fix it before continuing.")

    def save_users(self):
        with open(self.file_name, "w") as file:
            json.dump(self.users, file, indent=4)

    def register(self):
        username = input("Enter username: ").strip()

        if not username:
            print("Username cannot be empty.")
            return
        if username in self.users:
            print("User already exists.")
            return

        password = getpass("Enter password: ")

        if len(password) < 8 or len(password.encode()) > 72:
            print("Use 8 to 72 characters.")
            return

        hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
        self.users[username] = hashed_password.decode()
        self.save_users()
        print("Registration successful.")

    def login(self):
        username = input("Enter username: ").strip()
        password = getpass("Enter password: ")
        stored_hash = self.users.get(username)

        if (
            stored_hash
            and len(password.encode()) <= 72
            and bcrypt.checkpw(password.encode(), stored_hash.encode())
        ):
            print("Login Successful")
        else:
            print("Invalid username or password.")

    def menu(self):
        while True:
            print("\n===== Secure Login System =====")
            print("1. Register")
            print("2. Login")
            print("3. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.register()
            elif choice == "2":
                self.login()
            elif choice == "3":
                print("Goodbye")
                break
            else:
                print("Invalid choice")


if __name__ == "__main__":
    app = SecureLoginSystem()
    app.menu()
