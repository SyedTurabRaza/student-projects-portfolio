


def registration():
    reg = False                   #Flag for termination
    while reg == False:           #While loop used to keep calling until registered
        name = str(input("Enter customers name :"))                  # take inputs from user
        password = str(input("Enter your password (10 characters maximum) :"))
        phoneno = input("Enter customers phone number :")
        customerno = int(input("Enter the customer id :"))
        if any(char.isdigit() for char in name):               # Checks if there's any digits in the name
            print("Numbers are no allowed in your name, please retry.")
            continue
        elif len(str(phoneno)) > 15:               #checks if the phone number is greater than 15
            print("Phone number should be less than 15 digits")
            continue
        elif len(password) > 10:          #Checks if password has greater than 10 char
            print("Please re-enter password")
            continue
        elif not phoneno.isdigit():  # Checks if phone number contains only digits
            print("Invalid phone number. Please enter only numeric digits.")
            continue
        else:
            exist = False                #Checks if a customer ID exists
            try:
                with open("CustomerInfo.txt",'r') as file:   # opens file for read
                    for line in file:                   # looping through each line in text file
                        if "C" + str(customerno) in line.strip():    # checks if the id exists within the line
                            exist = True     # sets exist to true so registration isnt possible
                            print("exist")
                            break     # breaks program
                        else:
                            exist = False
            except FileNotFoundError:           # handles any errors related to file not existing
                print("File not found")
            if exist == False:             #If the id doesn't exist the code below will execute
                try:
                    with open("CustomerInfo.txt", 'a') as file:     # opens file to append
                        file.write(name+","+password+","+str(phoneno)+','+"C"+str(customerno)+"\n")     # writes the input to the file
                        reg = True               # stops the loop
                        print("The customer has been registered")
                except FileNotFoundError:
                    print("File wasnt found")


def servicereq():
    requested = False
    service_prices = {
        1: {'normal': 50, 'urgent': 80},
        2: {'normal': 60, 'urgent': 90},
        3: {'normal': 380, 'urgent': 430},
        4: {'normal': 180, 'urgent': 210},
        5: {'normal': 100, 'urgent': 150},
        6: {'normal': 80, 'urgent': 130}
    }

    while not requested:
        print("\nNo.                Service Type                            Service Fee")
        print("_________________________________________________________________________________")
        print("|1.  Remove virus, malware or spyware             Normal: RM 50   Urgent: RM 80 | ")
        print("|2.  Troubleshoot and fix computer running slow   Normal: RM 60   Urgent: RM 90 | ")
        print("|3.  Laptop screen replacement                    Normal: RM 380  Urgent: RM 430| ")
        print("|4.  Laptop battery replacement                   Normal: RM 180  Urgent: RM 210| ")
        print("|5.  Operating system format and installation     Normal: RM 100  Urgent: RM 150| ")
        print("|6.  Data backup and recovery                     Normal: RM 80   Urgent: RM 130| ")
        print("|_______________________________________________________________________________|")

        id = int(input("Enter the customer's number: "))
        service = int(input("Enter service number: "))
        if service not in service_prices:
            print("Enter a valid service.")
            break

        stype = input("Would you like the service to be urgent or normal: ").lower()
        if stype not in ["urgent", "normal"]:
            print("Invalid input.")
            continue

        sid = int(input("Enter service ID number: "))
        date = input("Enter collection date (DD/MM/YYYY): ")

        price = service_prices[service][stype]  # Get the price based on service and urgency

        try:
            found = False
            with open("CustomerInfo.txt", "r") as file:
                for line in file:
                    if "C" + str(id) in line.strip():
                        found = True
                        break
            if not found:
                print("Please register before requesting a service.")
                requested = True
                continue
        except FileNotFoundError:
            print("CustomerInfo.txt file was not found.")
            continue

        try:
            active = False
            with open("Service.txt", 'r') as file:
                for line in file:
                    if "C" + str(id) in line.strip():
                        print("You already have an active service. Please try again after service is completed.")
                        active = True
                        requested = True
                        break
        except FileNotFoundError:
            print("Service.txt file was not found.")

        if not active:
            try:
                with open("Service.txt", "a") as file:
                    file.write("S" + str(sid) + ",C" + str(id) + "," + str(service) + ",pending," + date + ","+str(
                        price) + "," + stype + "\n")
                print("Your service has been requested. The cost is RM" + str(price) + ". Thank you.")
                requested = True
            except FileNotFoundError:
                print("Service.txt file was not found.")


def recipt(s, a, sid):
    payed = False
    while payed == False:
        print("                                  ")
        print("__________Billing______________")
        print("Service :",s,"Total due :", a)
        due = int(input("Your total due is "+str(a)+' please pay here :'))
        if due < a:
            print("Total due is",a)
        elif due >a:
            print("Total due is",a)
        else:
            print("Payment has been made")
            payed = True
    if payed == True:
        exist = False
        invoice = int(input("Enter invoice number :"))
        try:
            with open("Payment.txt",'r') as file:
                for line in file:
                    if "I"+str(invoice) in line:
                        print("This invoice number exists please enter a valid invoice number")
                        exist = True
                        break
                    else:
                        exist = False
        except FileNotFoundError:
            print("File wasnt found")
        if exist == False:
            try:
                with open("Payment.txt",'a') as file:
                    file.write("S"+str(sid)+','+str(a)+','+"I"+str(invoice)+'\n')
                    print("Payment has been made")
                    print("                                                               ")
                    print("__________Invoice_______________")
                    print("Service No. :", "S" + str(sid), )
                    print("  ")
                    print("Requested Service :", str(s))
                    print("Total due :", str(a))
                    print("                          ")
                    print("______________________________")
            except FileNotFoundError:
                print("File not found")

def feedback():
    print('')
    print("____________FeedBack Review_____________")
    print("| 1. View all record                   |")
    print("| 2. View specific record              |")
    print("________________________________________")
    selec = int(input("Choose viewing mode :"))
    if selec == 1:
        try:
            with open("Feedback.txt", 'r') as file:
                for line in file:
                    print(line)
        except FileNotFoundError:
            print("File wasnt found")
    elif selec == 2:
        sid = int(input("Enter customers service id :"))
        found = False
        try:
            with open("Feedback.txt", 'r') as file:
                for line in file:
                    if "S" + str(sid) in line.strip():
                        found = True
                        break
                    else:
                        found = False

        except FileNotFoundError:
            print('File wasnt found')

        if found == True:
            try:
                with open("Feedback.txt", 'r') as file:
                    for line in file:
                        if "S"+str(sid) in line:
                            print(line)
            except FileNotFoundError:
                print("File wasnt found")

        else:
            print("Enter a valid selection.")










def payment():
    end = False         # end is set to False
    while end == False:      # while loop till end is true
        sid = int(input("Please enter customers service id :"))  #takes input from user for id
        try:               #code below checks if user exists
            found = False             # found is set to false
            with open("Service.txt", 'r') as file:        #opens file as read
                for line in file:                   # loops through lines
                    if "S"+str(sid) in line:        # checks if the id exists
                        end = True           # end is set to true
                        found = True         # found becomes true
                        break              # breaks program
                if found == False:       # checks if found is equal to found
                    print("Enter a valid id")
        except FileNotFoundError:          # runs if file isnt found
            print("File wasnt found")
        accept = False
        try:
            with open("Service.txt",'r') as file:
                for line in file:
                    if "S"+str(sid) in line:
                        if line.split(',')[3] == 'done':
                            accept = True
                            break
                        else:
                            print("Your service is pending.")
        except FileNotFoundError:
            print("File wasnt found")
        done = False
        try:
            with open("Payment.txt",'r') as file:
                for line in file:
                    if "S"+str(sid) in line:
                        print("You have already made the payment.")
                        done = True
                        break
        except FileNotFoundError:
            print("File wasnt found")



    if found == True and accept == True and done == False:
        try:
            with open("Service.txt", "r") as file:          #opens file to read
                for line in file:                    # looping each line in file
                    if "S"+str(sid) in line.strip():       #if the id is found the code below runs
                        service = line.split(',')[2]              #stores the data in the 1st index of the line to service
                        amount = line.split(',')[6]               ##stores the data in the 2nd index of the line to amount
        except FileNotFoundError:
            print("File wasnt found")
        if int(service) == 1:             #code below checks the service number and assigns the amount and service name and passes it to the function recipt
            if amount.strip() == "normal":
                recipt("Remove virus, malware or spyware", 50,sid)
            else:
                recipt("Remove virus, malware or spyware", 80, sid)
        elif int(service) == 2:
            if amount.strip() == "normal":
                recipt("Troubleshoot and fix computer running slow", 60, sid)
            else:
                recipt("Troubleshoot and fix computer running slow", 90, sid)
        elif int(service) == 3:
            if amount.strip() == "normal":
                recipt("Laptop screen replacement", 380, sid)
            else:
                recipt("Laptop screen replacement", 430, sid)
        elif int(service) == 4:
            if amount.strip() == "normal":
                recipt("Laptop battery replacement", 180, sid)
            else:
                recipt("Laptop battery replacement", 210, sid)
        elif int(service) == 5:
            if amount.strip() == "normal":
                recipt("Operating system format and installation", 100, sid)
            else:
                recipt("Operating system format and installation", 150, sid)
        elif int(service) == 6:
            if amount.strip() == "normal":
                recipt("Data backup and recovery", 80, sid)
            else:
                recipt("Data backup and recovery", 130, sid)
        else:
            print("Enter a valid input")

def regmenu():
    exit = False
    while exit == False:
        print("")
        print("_______________________Receptionist___________________________")
        print("| Select what operation you would like to perform            | ")
        print("|                                                            |")
        print("| 1. Register a customer.                                    |")
        print("| 2. Request a service.                                      |")
        print("| 3. Accept payment.                                         |")
        print("| 4. Give feedback.                                          |")
        print("| 5. Exist                                                   |")
        print("|____________________________________________________________|")
        selec = int(input("Enter selection :"))

        if selec == 1:
            registration()
        elif selec == 2:
            servicereq()
        elif selec == 3:
            payment()
        elif selec == 4:
            feedback()
        elif selec == 5:
            print("Thank you for using our service.")
            exit = True
        else:
            print("Please enter a valid selection.")










# Customer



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
    with open('Customerinfo.txt', 'r') as f:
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
    with open('Customerinfo.txt', 'r') as file:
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
    with open('Customerinfo.txt', 'w') as file:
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




#Tech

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
                        print("nvalid date format! Please enter in YYYY-MM-DD format.")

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

#Admin

def menu2():
    print("Menu")
    print("1.Register")
    print("2.View Record")
    print("3.Delete Record.")
    print("4.Update Password")
    print("5.View service record and salary")
    print("6.Exit")
    try:
        choice = int(input("Enter your choice:"))
        if choice == 1:
            try:
                with open("emp.txt", "a") as f:
                    for i in range(1):
                        emp = createemp()
                        f.write(str(emp))
                    print("Record added")
            except Exception as e:
                print("Error", e)

        elif choice == 2:
              try:
                num = 1
                with open("emp.txt", "r") as f:
                    for line in f:
                          emp = eval(line)
                          print(num,".")
                          print("Employee Type:", emp["etype"])
                          print("Employee ID:", emp["id"])
                          print("Employee Name:", emp["name"])
                          num = num + 1
              except Exception as e:
                    print("Error", e)
        elif choice == 3:
            deleter()
        elif choice == 4:
            updatepass()
        elif choice == 5:
            servicerep()
        elif choice == 6:
            print("Exiting...")
            exit()
        else:
            print("Invalid choice")
    except Exception as e:
        print("Error", e)


def  createadmin():
    name = input("Enter admin name:")
    password = input("Enter admin password:")
    return str({"name": name, "password": password}) + "\n"

def createemp():
    etype = input("Enter employee type:")
    techid = input("Enter employee id:")
    name = input("Enter employee name:")
    password = input("Enter employee password:")
    return str({"etype": etype, "id": techid, "name": name, "password": password}) + "\n"

def deleter():
    emp_id = input("Enter employee id to be deleted:")
    try:
        with open("emp.txt", "r") as f:
            lines = f.readlines()
        found = False
        with open("emp.txt", "w") as f:
            for line in lines:
                emp = eval(line.strip())
                if emp["id"] != emp_id:
                    f.write(line)
                else:
                    found = True
        if found:
            print("Record deleted successfully")
        else:
            print("Record not found")
    except Exception as e:
        print("Error while deleting record:", e)

def updateadminpass():
    adname = input("Enter admin name:")
    current_pass = input("Enter current password:")
    found = False
    try:
        with open("adminlogin.txt", "r") as f:
            lines = f.readlines()
        with open("adminlogin.txt", "w") as f:
            for line in lines:
                ad = eval(line.strip())
                if ad["name"] == adname:
                    if ad["password"] == current_pass:
                        new_pass = input("Enter new password:")
                        ad["password"] = new_pass
                        found = True
                    else:
                        print("Incorrect password.")
                f.write(str(ad) + "\n")
            if found:
                print("Password updated successfully.")
            else:
                print("No record found with that name.")
    except Exception as e:
        print("Error while updating password:", e)

def updatepass():
    emp_id = input("Enter employee id to be updated:")
    current_pass = input("Enter current password:")
    found = False
    try:
        with open("emp.txt", "r") as f:
            lines = f.readlines()
        with open("emp.txt", "w") as f:
            for line in lines:
                emp = eval(line.strip())
                if emp["id"] == emp_id:
                    if emp["password"] == current_pass:
                        new_pass = input("Enter new password:")
                        emp["password"] = new_pass
                        found = True
                    else:
                        print("Incorrect password.")
                f.write(str(emp) + "\n")
            if found:
                    print("Password updated successfully.")
            else:
                    print("No record found with that ID.")
    except Exception as e:
        print("Error while updating password:", e)
def login():
    attempts = 0
    max_attempts = 3

    while attempts < max_attempts:
        adname = input("Enter username: ")
        adpassword = input("Enter password: ")
        found = False

        try:
            with open("adminlogin.txt", "r") as f:
                lines = f.readlines()

            for line in lines:
                ad = eval(line.strip())
                if ad["name"] == adname and ad["password"] == adpassword:
                    found = True
                    break

            if found:
                print("Login successful")
                return
            else:
                attempts += 1
                print(f"Incorrect username or password. Attempts remaining: {max_attempts - attempts}")

        except Exception as e:
            print("Error:", e)

    print("Maximum login attempts exceeded. Exiting...")
    exit()


def servicerep():
    try:
        total = {}
        completed_services = {}

        with open("Service.txt", "r") as f:
            for line in f:
                lst = line.strip().split(",")
                empid = lst[7]
                pay = int(lst[5])
                status = lst[3]

                if status == "done":
                    if empid in total:
                        total[empid] += pay
                        completed_services[empid].append(line.strip())
                    else:
                        total[empid] = pay
                        completed_services[empid] = [line.strip()]

        num = 1
        for empid, pay in total.items():
            print(num, ".")
            print("Employee ID: ", empid)
            print("Total earned: ", pay, "RM")
            print("Completed Services:")
            for service in completed_services[empid]:
                print("   -", service)
            print()
            num += 1

    except Exception as e:
        print("Error", e)



def menu1():
    print("1.Login")
    print("2.Create Account")
    print("3.Update Password")
    print("4.Exit")
    try:
        first = int(input("Enter your choice:"))
        if first == 1:
            login()
            menu2()
        elif first == 2:
            try:
                with open("adminlogin.txt", "a") as f:
                    ad = createadmin()
                    f.write(str(ad))
                    print("Account created successfully")
            except Exception as e:
                print("Error", e)
        elif first == 3:
            updateadminpass()
        elif first == 4:
            print("Exiting...")
            exit()
        else:
            print("Invalid choice")
    except Exception as e:
        print("Error", e)


exits = False
while exits == False:
    print("")
    print("______________Welcome to Laptop Repair Services_______________")
    print("| Who do you want to login as?                               |")
    print("|                                                            |")
    print("| 1. Technician                                              |")
    print("| 2. Receptionist                                            |")
    print("| 3. Customer                                                |")
    print("| 4. Admin                                                   |")
    print("| 5. Exist                                                   |")
    print("|____________________________________________________________|")

    choice = int(input("Enter you preffered login choice : "))
    if choice == 1:
        from Techmain import run_technician
        run_technician()
    elif choice == 2:
        regmenu()
    elif choice == 3:
        from Custhmain import run
        run()
    elif choice == 4:
        menu1()
    elif choice == 5:
        exits = True
    else:
        print('Enter a valid input.')
