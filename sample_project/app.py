# app.py
# Simple user registration/login system (insecure by default)
import hashlib
import re
users = {}

def register():
    print("=== Register ===")
    username = input("Enter username: ")
    if not re.match(r'^[a-zA-Z0-9]{3,20}$', username):
        print("Invalid username")
        exit()
    password: str = input("Enter password: ")
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    users[username] = hashed_password
    print("User registered successfully!")
    print(hashed_password)


def login():
    print("=== Login ===")
    username = input("Enter username: ")
    password = input("Enter password: ")

    # Vulnerable: plain comparison, no hashing
    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    if username in users and users[username] == hashed_password:
        print("Login successful!")
    else:
        print("Login failed!")

def main():
    while True:
        print("\n1. Register\n2. Login\n3. Exit")
        choice = input("Choose option: ")
        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option")

if __name__ == "__main__":
    #secure error handling
    try:
        main()
    except Exception:
        print("An error occurred. Please try again.")
        
