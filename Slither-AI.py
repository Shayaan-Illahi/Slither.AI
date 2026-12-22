print("===SLITHER.AI, v1.0.0===")
line = "---------------"
print(line)
username = input("Enter username: ") #asks user for name

all_services = ["Password Cracker", "Calculator", "Number Sorter"]
#lists ALL services
available_services = ["Password Cracker", "Calculator", "Number Sorter"]
#lists all available services
selection_num = 0

while selection_num == 0:
    print("\n")
    print("What service would you like?: \n" \
    "Calculator\n" \
    "Password Cracker\n" \
    "Number Sorter\n" \
    "Select 0 to End Session")
    service_selection = input("Select from the above services: ") #selects service
    print("\n" * 4) #makes 4-line gap for next question
    
    if service_selection == "Password Cracker" and service_selection in available_services: #if the user picks password cracker
        user_input = input("Enter Password Here: ") #asks user for password
        print(user_input) #validates password
        
        #MATH
        length_of_password = len(user_input) #Generates the length of password
        unique_combinations = 64 ** length_of_password #Puts 64 (alphanumaric Alphabet)
        #to the power of the length of password
        
        machine_guesses = 10000000000 #per second
        
        
        time_to_crack_seconds = unique_combinations / machine_guesses #Seconds
        time_to_crack_hours = (time_to_crack_seconds / 60) / 60 #Hours
        time_to_crack_days = time_to_crack_hours / 24 #Days
        time_to_crack_years = time_to_crack_days / 365 #Years
        
        
        
        line = "---------------"
        
        #RESULTS
        print(line)
        print("Your Password:", user_input)
        print("Password Length:", length_of_password)
        print(line)
        print("Your Password would take: ")
        
        if time_to_crack_seconds < 15000000:
            #Seconds
            print(f" {time_to_crack_seconds:,.2f} Seconds,")
        
        elif time_to_crack_hours < 1000000:
            #Hours
            print(f"{time_to_crack_hours:,.2f} Hours,")
        elif time_to_crack_days < 50000:
            #Days
            print(f"{time_to_crack_days:,.2f} Days,")
        
        else:
            #Years
            print(f"{time_to_crack_years:,.2f} Years")
            #Generates Robot-Guessing Time
            print(f"if a robot could guess {machine_guesses:,.1f} guesses a second.")
            print("")
        print(line)
        session_token = int(input("Select 1 to end session, and 0 to select another service: "))
        if session_token == 0:
            continue
        else:
            selection_num = 1
    elif service_selection == "Calculator" and service_selection in available_services: #if the selected service is calculator
        vari_a = float(input("Input Variable A: "))
        vari_b = float(input("Input Variable B: "))
        
        print(line)
        addition = vari_a + vari_b
        subtraction = vari_a - vari_b
        multiply = vari_a * vari_b
        division = vari_a // vari_b
        
        print("Addition: " + str(addition))
        print("Subtraction: " + str(subtraction))
        print(line)
        print("Multiplication: " + str(multiply))
        print("Division: " + str(division))
        print(line)
        
        print(line)
        session_token = int(input("Select 1 to end session, and 0 to select another service: "))
        if session_token == 0:
            continue
        else:
            selection_num = 1
    
    elif service_selection == "Number Sorter" and service_selection in available_services:
        my_list = []
        list_filter = []
        integers = int(input("How many integers would you like to sort?: "))
        for i in range(integers):
            num = int(input("Input Integer: "))
            my_list.append(num)
            print(line)
        my_list.sort()
        for num in my_list:
            if num in list_filter:
                continue
            else:
                list_filter.append(num)
        list_filter.sort()
        print("The sorted list:", my_list)
        print("The unique-only list:", list_filter)
    
        print(line)
        session_token = int(input("Select 1 to end session, and 0 to select another service: "))
        if session_token == 0:
            continue
        else:
            selection_num = 1
        
    elif service_selection not in available_services and service_selection in all_services:
        print("Error--Service is not available!")
        continue
    elif service_selection == "0":
        selection_num = 1
    else:
        print("Error Code 404 - Page Not Found---Please try aagin!") #if the user
        #selects a service that is not available
        continue
    print("That's all, " + username + "!" )
