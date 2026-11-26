
# Store user roles in a dictionary
users = {
    "Rahul": "admin",
    "Amit": "user",
    "Priya": "manager"
}

# Create a decorator to check user role
def check_role(required_role):

    def decorator(func):

        def wrapper(username):

            # Check whether user exists
            if username not in users:
                print("Access Denied: User not found!")
                return

            # Check user role
            if users[username] == required_role:
                print("Access Granted!")
                func(username)
            else:
                print("Access Denied! Insufficient permissions.")

        return wrapper

    return decorator


# Apply decorator to multiple functions
@check_role("admin")
def delete_data(username):
    print(username, "can delete data.")


@check_role("manager")
def view_reports(username):
    print(username, "can view reports.")


@check_role("admin")
def add_user(username):
    print(username, "can add new users.")


# Test the functions
print("Checking Delete Data:")
delete_data("Rahul")
delete_data("Amit")

print("\nChecking View Reports:")
view_reports("Priya")
view_reports("Rahul")

print("\nChecking Add User:")
add_user("Rahul")
add_user("Amit")
