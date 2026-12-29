print("===SLITHER.AI, v1.1.3===")
line = "---------------"
print(line)
from datetime import datetime, timedelta, timezone
import random
import time

greetings_1_1 = ["Yo", "Hello", "Wazzup", "Aye", "Hey", "Whats Up"]
greetings_1_2 = ["How can I assist you?", "Whats on your mind?", "Anything I can help with?",\
"What do you need help with?","How can I help you?", "How're you doing?", "Fang, at your service!"]
username = input("Enter username: ") #asks user for name

print(random.choice(greetings_1_1) + ",", username + "! " + random.choice(greetings_1_2) + "\n")

    
all_services = ["Password Cracker", "Calculator", "Number Sorter", "Chatbot"]
#lists ALL services
available_services = ["Password Cracker", "Calculator", "Number Sorter", "Chatbot"]
#lists all available services
selection_num = 0
chatbot_token = 0
while selection_num == 0:
    print("Please select from the following services: \n"\
    "Calculator\n" \
    "Password Cracker\n" \
    "Number Sorter\n" \
    "Chatbot \n" \
    "Select 0 to End Session")
    service_selection = input(" ") #selects service
    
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
        print("Addition: " + str(addition))
        print("Subtraction: " + str(subtraction))
        print(line)
        print("Multiplication: " + str(multiply))
        if vari_b != 0:
            division = vari_a / vari_b
            print("Division: " + str(division))
        else:
            print("Cannot divide by zero!")
        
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
    
    elif service_selection == "Chatbot" and service_selection in available_services:
        chatbot_token = 0
        while chatbot_token == 0:
            print(line)
            print("Welcome to the Slither.AI chatbot page!\n"\
            "My name is Fang, your personal assistant.")
            print(random.choice(greetings_1_2), "\n", line)
            initial_contact = input("Select from the following:\n"
            "\nCurrent Time\n"\
            "Fun Activities\n"\
            "Interesting Facts\n"\
            "Influential People\n"\
            "Select 0 to go to Main Menu: ")
            print(line)
            all_questions = ["Current Time", "Fun Activities", "Interesting Facts", \
            "Influential People"]
            available_questions = ["Current Time", "Fun Activities", "Interesting Facts",\
            "Influential People"]
        
            if initial_contact == "Current Time" and initial_contact in available_questions:
                est = timezone(timedelta(hours=-5), name="EST")
                dt = datetime.now(est)
                print("The current date/time is", dt.strftime("%b %d, %Y at %I:%M %p"))  
                # MONTH DAY, YEAR at TIME AM/PM
                print(line)
                response = input("Is there anything you'd like assistance with?: ")
                if response in ["Yes", "yea", "Yea", "Yeah", "yes", "yeah", "Y", "y"]:
                    continue
                else:
                    print(line)
                    session_token = int(input("Select 1 to end session, and 0 to select another service: "))
                    if session_token == 0:
                        break
                    else:
                        chatbot_token = 1
                        selection_num = 1
                        break
                
            elif initial_contact == "Fun Activities" and initial_contact in available_questions:
                activities = ["Volleyball", "Soccer", "A Haircut", "A Boys/Girls Night Out",\
                "Reading Without Purpose", "A Gaming Night", "Designing Something Random",\
                "A Deep Clean", "Family Time", "A Digital Cleanup"]
                activity_value = 0
     
                chosen_activity = random.choice(activities)
                response = input("How about...\n" + chosen_activity + "?: ")
                if response in ["Yes", "yes", "Y", "y"]:
                    print("Great! I'm so glad you liked it, " + username + "!")
                    print(line)
                    response = input("Is there anything you'd like assistance with?: ")
                    if response in ["Yes", "yea", "Yea", "Yeah", "yes", "yeah", "Y", "y"]:
                        continue
                    else:
                        print(line)
                        session_token = int(input("Select 1 to end session, and 0 to select another service: "))
                        if session_token == 0:
                            break
                        else:
                            chatbot_token = 1
                            selection_num = 1
                            break
                else:
                    print("Please select 'Fun Activities' in the menu.")
                    continue
            elif initial_contact not in available_questions and initial_contact in all_questions:
                print("This question: " + initial_contact +  " is still being programmed!")
                continue
            elif initial_contact == "0":
                chatbot_token = 1
                
                
            elif initial_contact == "Influential People" and initial_contact in available_questions:
                people = ["Muhammad", "Isaac Newton", "Jesus Christ",\
                "Buddha", "Confucius", "St. Paul", "Ts'ai Lun", \
                "Johann Gutenberg", "Christopher Columbus", \
                "Albert Einstein", "Louis Pasteur", "Galileo Galilei", \
                "Aristotle", "Euclid", "Moses", "Charles Darwin", \
                "Shih Huang Ti", "Augustus Caesar", "Nicolaus Copernicus", \
                "Antoine Laurent Lavoisier", "Constantine the Great", \
                "James Watt", "Michael Faraday", "James Clerk Maxwell", \
                "Martin Luther", "George Washington", "Karl Marx", \
                "Orville Wright and Wilbur Wright", "Genghis Khan", \
                "Adam Smith", "Edward de Vere", "John Dalton", \
                "Alexander the Great", "Napoleon Bonaparte", \
                "Thomas Edison", "Antony van Leeuwenhoek", \
                "William T. G. Morton", "Guglielmo Marconi", "Adolf Hitler", \
                "Plato", "Oliver Cromwell", "Alexander Graham Bell", \
                "Alexander Fleming", "John Locke", "Ludwig van Beethoven",\
                "Werner Heisenberg", "Louis Daguerre", "Simon Bolivar", \
                "Rene Descartes", "Michelangelo", "Pope Urban II", \
                "'Umar ibn al-Khattab", "Asoka", "St. Augustine", \
                "William Harvey", "Ernest Rutherford", "John Calvin", \
                "Gregor Mendel", "Max Planck", "Joseph Lister",\
                "Nikolaus August Otto", "Francisco Pizarro", \
                "Hernando Cortes", "Thomas Jefferson", "Queen Isabella I",\
                "Joseph Stalin", "Julius Caesar", "William the Conqueror", \
                "Sigmund Freud", "Edward Jenner", "William Conrad Rontgen",\
                "Johann Sebastian Bach", "LaoTzu", "Voltaire", \
                "Johannes Kepler"]
                
                num = random.randint(0, len(people) - 1)
                chosen_person = people[num]
                rank = num + 1
                
                
                if num == 2 or num == 22 or num == 32 \
                or num == 42 or num == 52 or num == 62 or num == 72 or \
                num == 82:
                    suffix = "nd"
                elif num == 3 or num == 23 or num == 33 or num == 43 \
                or num == 53 or num == 63 or num == 73 or num == 83:
                    suffix = "rd"
                else:
                    suffix = "th"
                    
                print(chosen_person, "is the", str(rank) + suffix, \
                "most influential person of all time!")
                print(line)
                response = input("Is there anything you'd like assistance with?: ")
                if response in ["Yes", "yea", "Yea", "Yeah", "yes", "yeah", "Y", "y"]:
                    continue
                else:
                    print(line)
                    session_token = int(input("Select 1 to end session, and 0 to select another service: "))
                    if session_token == 0:
                        break
                    else:
                        chatbot_token = 1
                        selection_num = 1
                        break


            elif initial_contact == "Interesting Facts" and initial_contact in available_questions:
                facts = ["Spain won the 2026 FIFA World Cup", \
                "The oldest person in recorded history was Jeanne Calment, who died at 122",\
                "Usain Bolt is the fastest person in the world",\
                "Liechtenstein has the highest GDP per capita",\
                "Cristiano Ronaldo has scored the most goals in soccer history",\
                "My developer is the best Python Coder ever",\
                #hehe
                "Rice is the most eaten food in the world",\
                "LEGO is considered the most popular toy of all time",\
                "MrBeast is the largest Youtuber in the world",
                "Michel Lotito eat an entire Cessna 150 between 1978 and 1980",]
                print("Did you know that... " + random.choice(facts) +"?")
                response = input()
                if response in ["No!", "No", "no!", "no", "n", "N"]:
                    print("Great! I'm so glad you liked it, " + username + "!")
                    print(line)
                    response = input("Is there anything you'd like assistance with?: ")
                    if response in ["Yes", "yea", "Yea", "Yeah", "yes", "yeah", "Y", "y"]:
                        continue
                    else:
                        print(line)
                        session_token = int(input("Select 1 to end session, and 0 to select another service: "))
                        if session_token == 0:
                            break
                        else:
                            chatbot_token = 1
                            selection_num = 1
                            break
                else:
                    print("Please select 'Interesting Facts' in the menu.")
                    continue
            else:
                print("Error 404 -- Page Not Found!")
                continue
        

    elif service_selection not in available_services and service_selection in all_services:
        print("Error--Service: " + "'" + service_selection + "'" + " is not available!") #if the service is listed but not available
        print(line)
        session_token = int(input("Select 1 to end session, and 0 to select another service: "))
        if session_token == 0:
            continue
        else:
            selection_num = 1
            
            
    elif service_selection == "0":
        selection_num = 1
    else:
        print("Error Code 404 - Page Not Found---Please try again!") #if the user
        #selects a service that does not exist
        continue
print("That's all, " + username + "!" )
