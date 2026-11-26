
# Create a sample log file
with open("app_logs.txt", "w") as file:
    file.write("INFO: Application started\n")
    file.write("ERROR: Database connection failed\n")
    file.write("INFO: User logged in\n")
    file.write("ERROR: File not found\n")
    file.write("WARNING: Low memory\n")
    file.write("ERROR: Database connection failed\n")
    file.write("INFO: Application closed\n")

try:
    # Create a generator to read file line by line
    def read_logs(filename):
        with open(filename, "r") as file:
            for line in file:
                yield line.strip()

    # Dictionary to count errors
    error_count = {}

    # Process logs using loop
    for log in read_logs("app_logs.txt"):

        # Filter error messages
        if "ERROR" in log:
            print("Error Found:", log)

            # Count occurrences using dictionary
            if log in error_count:
                error_count[log] += 1
            else:
                error_count[log] = 1

    # Display error counts
    print("\nError Occurrences:")

    for error, count in error_count.items():
        print(error, ":", count)

except FileNotFoundError:
    print("Error: Log file not found.")

except PermissionError:
    print("Error: Permission denied.")

except OSError as e:
    print("File handling error:", e)
