# Dictionary containing service details including type, normal, and urgent fees
services = {
    1: {"service_type": "Remove virus, malware or spyware", "normal": 50, "urgent": 80},
    2: {"service_type": "Troubleshoot and fix computer running slow", "normal": 60, "urgent": 90},
    3: {"service_type": "Laptop screen replacement", "normal": 380, "urgent": 430},
    4: {"service_type": "Laptop battery replacement", "normal": 180, "urgent": 210},
    5: {"service_type": "Operating System Format and Installation", "normal": 100, "urgent": 150},
    6: {"service_type": "Data backup and recovery", "normal": 80, "urgent": 130}
}

# Dictionary mapping service numbers to service descriptions
service = {
    1: "Remove virus, malware or spyware",
    2: "Troubleshoot and fix computer running slow",
    3: "Laptop screen replacement",
    4: "Laptop battery replacement",
    5: "Operating System Format and Installation",
    6: "Data backup and recovery",
}

def login():

    empname = input("Enter username:")
    emppassword = input("Enter password:")
    found = False
    personalinfo=dict()
    try:
        with open("emp.txt", "r") as f:
            lines = f.readlines()
        for line in lines:
            ad = eval(line.strip())
            # Check credentials and employee type
            if ad["name"] == empname and ad["password"] == emppassword and ad["etype"] == "Technician":
                found = True
                personalinfo=ad
                break
        if found:
            print("Login successful")
            return True, personalinfo
        else:
            print("Incorrect username or password")
            return False,personalinfo
    except Exception as e:
        print("Error", e)

def menu(acc):

    print("\n" + "=" * 42)
    print("|{:^40}|".format(f"Welcome, {acc['name']}"))
    print("=" * 42)
    print("|  [1] View Requested Services          |")
    print("|  [2] Complete a Service               |")
    print("|  [3] Update Completion Description    |")
    print("|  [4] Update Profile                   |")
    print("|  [5] Exit                             |")
    print("=" * 42)

    # Loop to get a valid menu choice from the user
    while True:
        try:
            choice = int(input("Enter your choice (1-5): ").strip())
            if 1 <= choice <= 5:
                return choice
            else:
                print("Invalid input! Please enter a number between 1 and 5.")
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def handle_action(choice, acc):


    if choice == 1:
        view_requested_service(acc)
    elif choice == 2:
        service_completed(acc)
    elif choice == 3:
        update_completion(acc)
    elif choice == 4:
        update_profile(acc)
    elif choice == 5:
        print("Exiting program...")
        exit()  # Exit the program
    else:
        print("Invalid choice! Please enter a valid option.")


def view_requested_service(acc):


    data = []  # List to store matched service records
    userid = acc['id'].strip().lower()  # Extract and normalize user ID

    try:
        # Open the service log file to read user service records
        with open('service_request.txt', 'r') as f:
            header = f.readline().strip().split(',')  # Read and store the header
            lines = f.readlines()  # Read all remaining lines (service records)

            # Loop through each service log entry
            for line in lines:
                row_file = line.strip().split(',')  # Split the line into individual fields

                # Check if the user ID from the file matches the logged-in user's ID
                if row_file[-1].strip().lower() == userid:
                    try:
                        # Convert service ID to actual service type from the 'services' dictionary
                        service_id = int(row_file[2])  # Ensure it's an integer
                        row_file[2] = services[service_id]['service_type']
                    except (ValueError, KeyError):
                        row_file[2] = "Unknown Service"  # Handle invalid service IDs

                    # Create a dictionary mapping column names to values (excluding first column)
                    data.append(dict(zip(header, row_file)))

        # Display the results in a readable format
        if data:
            print("\nRequested Services:")
            print("=" * 40)
            for i in data:
                print('-' * 40)
                for key, value in i.items():
                    print(f'{key} : {value}')
            print("=" * 40)
        else:
            # If no matching ID is found, inform the user and return to the menu
            print("No services found for this user ID.")
            menu(acc)  # Redirect user back to the menu

    except FileNotFoundError:
        print("Error: 'service_request.txt' file not found. Please check the file location.")

def update_completion(acc):

    import datetime  # Import datetime for handling date-related operations

    updated_data = []  # Stores all rows, including updates
    data = []  # Stores updated values for validation check
    target = acc['id']  # Get technician ID from the logged-in user

    # Prompt the user for a service ID to update
    serviceid = input("Enter completed service ID: ").strip()

    # Open the database file and read its contents
    with open('service_request.txt', 'r') as file:
        lines = file.readlines()

        if not lines:  # Check if the file is empty
            print("The file is empty!")
            return

        # Extract the header row and store it
        header = lines[0].strip().split(',')
        updated_data.append(header)

        # Iterate through each row of data (excluding the header)
        for line in lines[1:]:
            row = line.strip().split(',')

            # Validate the service ID and technician ID
            if row[0].strip().lower() == serviceid.lower() and row[-1].strip().lower() == target.lower():
                # Display a formatted menu for service status options
                print("\n" + "=" * 30)
                print("   Service Status Options   ")
                print("=" * 30)
                print("[1] Pending")
                print("[2] In Progress")
                print("=" * 30)

                # Prompt user for the new service status
                try:
                    status = int(input("Enter new status (1/2): ").strip())
                    while status not in [1, 2]:  # Validate input
                        print("Invalid input! Please enter either 1 or 2.")
                        status = int(input("Enter new status (1/2): ").strip())

                    # Update the row with the selected status
                    row[4] = '-'  # Reset collection date
                    row[3] = 'Pending' if status == 1 else 'In Progress'

                    # Track changes for confirmation
                    data.extend([row[3], row[4]])

                except ValueError:
                    print("Invalid input! Please enter a number (1 or 2).")

            # Append the (modified or unmodified) row to updated_data
            updated_data.append(row)

    # Write the updated records back to the file
    with open('service_request.txt', 'w') as file:
        for row in updated_data:
            file.write(','.join(row) + '\n')

    # Display success or failure message
    if data:
        print("Database updated successfully!")
    else:
        print("Invalid service ID or no changes made.")

def service_completed(acc):


    import datetime  # Import datetime for date validation

    updated_data = []  # Stores all rows including updates
    data = []  # Stores updated values for validation check
    target = acc['id']  # Get technician ID from the logged-in user

    # Get the service ID to mark as completed
    serviceid = input("Enter completed service ID: ").strip()

    # Open the database file and read its contents
    with open('service_request.txt', 'r') as file:
        lines = file.readlines()

        if not lines:  # Check if the file is empty
            print("The file is empty!")
            return

        # Extract the header row and store it
        header = lines[0].strip().split(',')
        updated_data.append(header)

        # Iterate through each row of data (excluding the header)
        for line in lines[1:]:
            row = line.strip().split(',')

            # Validate the service ID, technician ID, and ensure service is not already marked 'done'
            if (
                row[0].strip().lower() == serviceid.lower() and
                row[-1].strip().lower() == target.lower() and
                row[3].strip().lower() != 'done'
            ):
                row[3] = "done"  # Mark service as completed

                # Prompt the user for a valid collection date
                while True:
                    col_date = input("Enter collection date (yyyy-mm-dd): ").strip()

                    try:
                        # Try parsing the input date
                        parsed_date = datetime.datetime.strptime(col_date, "%Y-%m-%d").date()

                        # Ensure it's in the future
                        if parsed_date <= datetime.date.today():
                            print(" Collection date must be in the future.")
                        else:
                            break  # Exit loop when valid

                    except ValueError:
                        print("invalid date format! Please enter in YYYY-MM-DD format.")

                row[4] = col_date  # Store the new collection date
                data.extend([row[3], row[4]])  # Track changes for confirmation

            # Append the (modified or unmodified) row to updated_data
            updated_data.append(row)

    # Write the updated records back to the file
    with open('service_request.txt', 'w') as file:
        for row in updated_data:
            file.write(','.join(row) + '\n')

    # Display success or failure message
    if data:
        print("Database updated successfully!")
    else:
        print("Invalid service ID or service already marked as 'done'.")


def update_profile(user_data):


    file_path = "emp.txt"
    user_id = user_data["id"]  # Get user ID from passed dictionary
    updated_records = []  # Store updated user records
    found = False  # Track if the user was found

    # Read the file line by line
    with open(file_path, "r") as file:
        lines = file.readlines()

    if not lines:  # Check if file is empty
        print("The user list is empty!")
        return

    # Process each line (each line is a dictionary as string)
    for line in lines:
        line = line.strip()
        if not line:
            continue

        try:
            record = eval(line)
        except (SyntaxError, ValueError):
            print(f"Skipping invalid record: {line}")
            continue

        # If the ID matches, prompt for updates
        if record["id"] == user_id:
            found = True
            print(f"Updating profile for {record['name']}")

            for key in record.keys():
                if key in ["id", "etype"]:
                    continue  # Skip updating the ID and type

                new_value = input(f"Enter new {key} (leave blank to keep '{record[key]}'): ").strip()
                if new_value:
                    record[key] = new_value  # Update the value

        # Store updated record in the correct format
        updated_records.append(f"{record}\n")

    # If user not found, display a message
    if not found:
        print(f"User with ID {user_id} not found.")
        return

    # Write updated records back to the file
    with open(file_path, "w") as file:
        file.writelines(updated_records)

    print("Profile updated successfully!")


