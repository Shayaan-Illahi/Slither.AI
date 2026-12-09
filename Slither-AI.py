print("===SuperCoolPasswordChecker, V1===")
username = input("Enter username: ") #asks user for name
print("\n" * 4) #makes 4-line gap for next question

user_input = input("Enter Password Here (lowercase only): ") #asks user for password
print(user_input) #validates password

#MATH
length_of_password = len(user_input) #Generates the length of password
unique_combinations = 26 ** length_of_password #Puts 26 (lowercase Alphabet)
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

#Seconds
print(line)
print(f"Your Password would take:\n {time_to_crack_seconds:,.2f} Seconds,")

#Hours
print(line)
print(f"{time_to_crack_hours:,.2f} Hours,")

#Days
print(line)
print(f"{time_to_crack_days:,.2f} Days,")

#Years
print(line)
print(f"and {time_to_crack_years:,.2f} Years")
#Generates Robot-Guessing Time
print(f"if a robot could guess {machine_guesses:,.1f} guesses a second.")
print("")
print(line)
#Greets the user
print("Goodbye, " + username + ".")
