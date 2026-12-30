stored_user = "admin"
stored_pass = "1234"

try:
    user = input("Enter username: ")
    password = input("Enter password: ")

    if not user or not password:
        raise ValueError("Username and password cannot be empty.")

    if user == stored_user and password == stored_pass:
        print("Login successful!")
    else:
        print("Wrong username or password.")

except ValueError as err:
    print(f"Error: {err}")
