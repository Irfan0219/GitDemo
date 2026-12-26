def login(username, password):
    # Placeholder for login logic
    if username == "admin" and password == "password":
        return "Login successful"
    else:
        return "Invalid credentials"
print(login("admin", "password"))