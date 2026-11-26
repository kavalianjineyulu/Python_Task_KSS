
try:
    # Create Employee class
    class Employee:
        def __init__(self, emp_id, name, salary):
            self.emp_id = emp_id
            self.name = name
            self.salary = salary

        def display(self):
            print("Employee ID:", self.emp_id)
            print("Name:", self.name)
            print("Salary:", self.salary)
            print("----------------------")

    # Store employees in a dictionary
    employees = {}

    n = int(input("Enter number of employees: "))

    for i in range(n):
        print("\nEnter Employee Details")

        emp_id = input("Enter Employee ID: ")
        name = input("Enter Employee Name: ")

        try:
            salary = float(input("Enter Employee Salary: "))

            if salary < 0:
                raise ValueError("Salary cannot be negative")

            emp = Employee(emp_id, name, salary)

            employees[emp_id] = emp

        except ValueError as e:
            print("Invalid salary:", e)
            continue

    # Save employee data to file
    with open("employees.txt", "w") as file:
        for emp in employees.values():
            file.write(
                f"{emp.emp_id}, {emp.name}, {emp.salary}\n"
            )

    print("\nEmployee data saved successfully!")

    # Display all employees
    print("\nAll Employee Details")

    for emp in employees.values():
        emp.display()

except ValueError:
    print("Error: Please enter a valid number.")

except OSError as e:
    print("File error:", e)
