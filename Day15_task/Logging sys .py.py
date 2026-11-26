
try:
    # Open file in append mode
    file = open("user_logs.txt", "a")

    while True:
        # Take user input
        action = input("Enter user action (or type 'exit' to stop): ")

        # Stop the loop
        if action.lower() == "exit":
            print("Logging stopped.")
            break

        # Store log in file
        file.write(action + "\n")

        print("Log saved successfully!")

    file.close()

except FileNotFoundError:
    print("Error: File not found.")

except PermissionError:
    print("Error: Permission denied.")

except OSError as e:
    print("File error:", e)

finally:
    print("Program completed.")
