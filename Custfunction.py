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

# Function to log in the user by checking credentials from 'customerinfo.txt'
def login_user():
    usrn = input('Username: ')  # Get username input
    pwd = input('Password: ')   # Get password input

    # Open and read the user list file
    with open('customerList.txt', 'r') as f:
        lines = f.readlines()  # Read all lines from the file

        # Iterate through each user record in the file (skipping the header)
        for line in lines[1:]:
            row = line.split(',')  # Split the line into fields
            usr_cls = row[-1].strip()  # Extract the user's role (last column)

            # Check if the username and password match
            if usrn == row[0] and pwd == row[1]:
                return True, row  # Login successful, return user details

    # If no match is found, return False
    return False, '0'

# Function to display the user menu
def menu_user(row):
    print("\n" + "╔" + "═"*30 + "╗")
    print("║{:^30}║".format(f"Welcome {row[0]}"))  # Display username
    print("╠" + "═"*30 + "╣")
    print("║  1. Change Requested Service ║")
    print("║  2. View Services            ║")
    print("║  3. Provide Feedback         ║")
    print("║  4. Update Profile           ║")
    print("║  5. Exit                     ║")
    print("╚" + "═"*30 + "╝")

    # Loop to get a valid menu choice from the user
    while True:
        choice = int(input("Please enter your choice (1-5): ").strip())
        if choice < 6:
            return choice  # Return valid choice
        else:
            print("Invalid input. Please enter a number between 1 and 5.\n")

# Function to execute actions based on user choice
def action(choice, row):
    if choice == 1:
        change_service(row)  # Call function to change service
    if choice == 2:
        view(row)  # Call function to view services
    if choice == 3:
        feedback(row)  # Call function to provide feedback
    if choice == 4:
        update_profile(row)  # Call function to update profile
    if choice == 5:
        return 0  # Exit the program


# Function to view the requested service details of a user
def view(row):
    data = dict()  # Dictionary to store user service details
    userid = row[-1]  # Extract user ID from the logged-in user row

    # Open the service log file to read user service records
    with open('Service.txt', 'r') as f:
        header = f.readline().strip().split(',')  # Read the header line and split into columns
        lines = f.readlines()  # Read all remaining lines (service records)

        # Loop through each service log entry
        for line in lines:
            row_file = line.strip().split(',')  # Split the line into individual fields

            # Check if the user ID from the file matches the logged-in user's ID
            if row_file[1].lower() == userid.strip().lower():
                # Replace the service ID with the actual service type from the 'services' dictionary
                row_file[2] = services[int(row_file[2])]['service_type']

                # Create a dictionary mapping column names to values (excluding first column)
                data = dict(zip(header[1:], row_file[1:]))

    # If data exists (user ID found in service log), display service details
    if data:
        for key, value in data.items():
            print(f'{key} : {value}')
    else:
        # If no matching ID is found, inform the user and return to the menu
        print(f'Id not found')
        menu_user(row)  # Redirect user back to the menu


def change_service(user_data):
    """
    Allows a user to update a pending service request in the service log.

    The function reads the service log file, identifies pending service requests
    associated with the logged-in user, and allows them to update specific details.

    It validates inputs, ensures the requested service exists, and updates the log accordingly.
    """

    updated_service_log = []  # List to store the modified data for writing back to the file
    updated_row_data = []  # Stores the updated values for the modified entry
    user_id = user_data[-1]  # Extract user ID from the logged-in user row
    pending_service_ids = []  # Stores service IDs that are still pending for the user

    # Read the service log file
    with open('Service.txt', 'r') as file:
        lines = file.readlines()

        if not lines:  # Check if the file is empty
            print("The service log is empty!")
            return

        # Identify the user's pending services
        for line in lines:
            entry = line.strip().split(',')
            if entry[1].lower() == user_id.strip().lower() and entry[3].lower() == 'pending':
                pending_service_ids.append(entry[0])  # Store service ID

    # If no pending services exist, notify the user
    if not pending_service_ids:
        print("No pending services found for your account.")
        return

    # Display pending service IDs for the user
    print("Pending Services:")
    for service_id in pending_service_ids:
        print(service_id)

    # Prompt the user to select a service to update
    selected_service_id = input("Enter the service ID to be updated: ").strip()
    while selected_service_id not in pending_service_ids:
        print("Invalid service ID. Please enter a valid service ID from the list.")
        selected_service_id = input("Enter the service ID to be updated: ").strip()

    # Display available services for updating
    print("\nAvailable Services:")
    for service_id, service_name in service.items():
        print(f"{service_id}: {service_name}")

    # Extract and store the header row
    header_columns = lines[0].strip().split(',')
    updated_service_log.append(header_columns)  # Retain the header row for writing back

    # Process each entry in the service log
    for line in lines[1:]:
        entry = line.strip().split(',')

        # Check if this is the row that needs updating
        if entry[0].strip().lower() == selected_service_id.lower():
            for index, value in enumerate(entry):
                updated_value = None  # Variable to store new input from user

                # If the column corresponds to the service type (column index 2)
                if index == 2:
                    updated_value = input(
                        f"Enter new {header_columns[index]} (leave blank to keep '{value}'): ").strip()

                    # Ensure the new value is valid
                    if updated_value:
                        while validate(header_columns[index], updated_value) or int(
                                updated_value) not in service.keys():
                            print(f"Invalid {header_columns[index]}. Please enter a valid service ID.")
                            updated_value = input(
                                f"Enter new {header_columns[index]} (leave blank to keep '{value}'): ").strip()

                # If the column corresponds to the service urgency level (column index 6)
                if index == 6:
                    updated_value = input(
                        f"Enter new {header_columns[index]} (leave blank to keep '{value}'): ").strip()

                    # Ensure the urgency level is either 'normal' or 'urgent'
                    if updated_value:
                        while validate(header_columns[index], updated_value) or updated_value.lower() not in ['normal',
                                                                                                              'urgent']:
                            print(f"Invalid {header_columns[index]}. Please enter 'normal' or 'urgent'.")
                            updated_value = input(
                                f"Enter new {header_columns[index]} (leave blank to keep '{value}'): ").strip()

                        # Update the service price based on the new urgency level
                        entry[-2] = str(services[int(entry[2])][updated_value.lower()])

                # Update the row data with new values or keep existing values
                entry[index] = updated_value if updated_value else value
                updated_row_data.append(entry[index])

        # Append this (possibly modified) row back to the service log list
        updated_service_log.append(entry)

    # Write the updated data back to the service log file
    with open('Service.txt', 'w') as file:
        for row in updated_service_log:
            file.write(','.join(row) + '\n')

    # Create a dictionary of updated fields for reference
    updated_details = dict(zip(header_columns[2:], updated_row_data))

    print("Service updated successfully!")


def feedback(user_data):
    """
    Allows a user to provide feedback for a completed service.

    The function reads the service log file, displays the services associated
    with the user, and prompts them to enter feedback for a specific service ID.

    Feedback is then stored in a separate 'feedback.txt' file.
    """

    feedback_data = []  # Stores service ID and user feedback
    user_id = user_data[-1]  # Extract user ID from the provided row
    user_services = []  # List of services associated with the user

    # Read the service log file to retrieve user-specific services
    with open('Service.txt', 'r') as file:
        lines = file.readlines()

        if not lines:  # Check if the service log file is empty
            print("The service log is empty!")
            return

        # Identify services associated with the user
        for line in lines:
            service_entry = line.strip().split(',')
            if service_entry[1].lower() == user_id.strip().lower():
                user_services.append(service_entry[0])  # Store service ID

    # Display user's service history
    print("Your Service List:")
    for service_id in user_services:
        print(service_id)

    # Prompt user to select a service for feedback
    selected_service_id = input("Enter the service ID for which you want to give feedback: ").strip()
    while selected_service_id not in user_services:
        print("Invalid service ID. Please enter a valid one from the list.")
        selected_service_id = input("Enter the service ID for which you want to give feedback: ").strip()

    # Collect feedback from the user
    user_feedback = input("Enter your feedback: ").strip()

    # Store service ID and feedback
    feedback_data.append(selected_service_id)
    feedback_data.append(user_feedback)

    # Append feedback to the feedback file
    with open('Feedback.txt', 'a') as file:
        file.writelines('\n' + ','.join(feedback_data))

    print("Thank you! Your feedback has been recorded.")


def update_profile(user_data):
    """
    Allows a user to update their profile information.

    The function reads the 'customerinfo.txt' file, locates the user's profile based on their ID,
    prompts for updates on each field (except the ID), and writes the updated profile
    information back to the file.
    """

    updated_records = []  # Stores all records, including the updated ones
    updated_fields = []  # Stores updated values for modified fields
    user_id = user_data[-1]  # Extract the user ID from the provided row

    # Read the user database file
    with open('customerList.txt', 'r') as file:
        lines = file.readlines()

        if not lines:  # Check if the file is empty
            print("The user list is empty!")
            return

        # Extract and store the header row
        headers = lines[0].strip().split(',')
        updated_records.append(headers)

        # Iterate through each row in the user database
        for line in lines[1:]:
            user_record = line.strip().split(',')

            # Check if the row matches the user's ID
            if user_record[-1].strip().lower() == user_id.strip().lower():
                print(f"Updating profile for {user_record[0]}")

                # Iterate through each column except the last one (user ID)
                for i, current_value in enumerate(user_record[:-1]):

                    # Prompt the user to input a new value
                    new_value = input(f"Enter new {headers[i]} (leave blank to keep '{current_value}'): ").strip()

                    # Validate input (if needed)
                    if new_value:
                        while validate(headers[i], new_value):
                            print(f'Invalid input! Please enter a valid {headers[i]}.')
                            new_value = input(f"Enter new {headers[i]} (leave blank to keep '{current_value}'): ").strip()

                    # Update the value only if new input is provided
                    user_record[i] = new_value if new_value else current_value

                # Store the modified record
                updated_fields.append(user_record[i])

            # Append the record (updated or unchanged) to the final records list
            updated_records.append(user_record)

    # Write the updated records back to the user list file
    with open('customerList.txt', 'w') as file:
        for record in updated_records:
            file.write(','.join(record) + '\n')

    print("Profile updated successfully!")


def validate(column_name, user_input):
    """
    Validates input based on the column type.
    """

    # Ensure input is a string and remove extra spaces
    user_input = user_input.strip()

    # Validate phone number fields (must be exactly 8 digits and numeric)
    if "tel" in column_name.lower():
        if not user_input.isdigit() or len(user_input) != 8:
            return True  # Invalid input

    # Validate service ID (must be numeric)
    elif "service" in column_name.lower():
        if not user_input.isdigit():
            return True  # Invalid input

    # Validate general text input (must contain at least one alphabetic character)
    else:
        if not any(char.isalpha() for char in user_input):
            return True  # Invalid input

    return False  # Valid input
