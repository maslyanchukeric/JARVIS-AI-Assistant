#this imports the time module to use the strftimeit c function
import random
import time

from JarvisMemory import JarvisMemory

#function to display the menu options
def display_menu():
    print("Please choose an option:")
    print("1. Say Hello")
    print("2. Tell a Joke")
    print("3. Tell the time & date")
    print("4. Change Name")
    print("5. Jarvis Introduction")
    print("6. Calculator")
    print("7. Exit")

#function to say hello to the user
def say_hello():
    greetings = [f"Hello, {name}! How can I assist you today?", f"Hi there, {name}! What can I do for you?", f"Hey, {name}! How's it going?"]

    #print a random greeting from the list
    print(random.choice(greetings))

    #print space
    print()

#function to tell a joke to the user
def tell_joke():

    #list of jokes
    jokes = ["Why don't scientists trust atoms? Because they make up everything!",
             "Why did the scarecrow win an award? Because he was outstanding in his field!",
             "Why did the bicycle fall over? Because it was two-tired!"]

    #print a random joke from the list
    print(random.choice(jokes))    

     #print space
    print()

#function to tell the time and date
def tell_time_date():
    #get the current time and date
    #output: Date: 11/24/2026 Time: 1:33 PM 
    print(time.strftime("Date: %m/%d/%Y Time: %I:%M %p"))

    #print space
    print()

#function to exit the program
def exit_program():
    print(f"Goodbye, {name}! Have a great day!")

    #print space
    print()

#function to introduce Jarvis to the user
def jarvis_intro():
    print("Hello! I am Jarvis, your personal assistant. I can help you with various tasks such as telling jokes, providing the current time and date, and more. How can I assist you today?")

    #print space
    print()

#function to get the user's name from the JarvisMemory class
def get_user_name():
    #loads the user's name from the file if it exists
    loaded_name = JarvisMemory().load_name()

    #check if the loaded name is not None and is valid, if it is not None, greet the user by name
    if loaded_name is not None and is_valid_name(loaded_name):
        name = loaded_name
        print(f"Welcome back, {name}!")
        print("How can i assist you today?")
    else:
        #Asking for the user's name and greeting them
        name = input("Please enter your Name: ").strip()

        #removes any extra spaces in the name 
        name = remove_extra_spaces(name)  

        #loops through the input until the user enters a valid response
        while name == "" or not is_valid_name(name):
            name = input("Please enter your Name: ").strip()

            # removes any extra spaces in the name
            name = remove_extra_spaces(name)

        #create an instance of the JarvisMemory class
        memory = JarvisMemory()

        #call the save name method to save the user's name to a file
        memory.save_name(name)

        #Javis introduces itself 
        print("Hello! I am Jarvis, your personal assistant.")

        #Jarvis greets the user by name
        print(f"Nice to meet you, {name}!")

    return name

    #print space
    print()

#function to change the user's name
def change_user_name():
    #find then name
    loaded_name = JarvisMemory().load_name()

    #check if the loaded name is not None, if it is not None, greet the user by name
    if loaded_name is not None:
        name = loaded_name
        print(f"Your current name is {name}.")

        #ask if they want to change their name
        change_name = input("Would you like to change your name? (yes/no): ").strip().lower()

        #loops to ensure the user enters a valid response
        while change_name not in ["yes", "sure", "yeah", "why not", "no", "nah", "im good", "nope", "not now", "cancel"]:
            change_name = input("Please enter 'yes' or 'no': ").strip().lower()

        if change_name in ["yes", "sure", "yeah", "why not"]:
            #ask for the new name
            new_name = input("Please enter your new name: ").strip()

            #removes any extra spaces in the name
            new_name = remove_extra_spaces(new_name) 

            #loops through the input until the user enters a valid response
            while new_name == "" or new_name.lower() == name.lower() or not is_valid_name(new_name):

                #error message if the new name is invalid
                print("Invalid input. Please enter a different name.")

                #ask for the new name
                new_name = input("Please enter your new name: ").strip()

                #calls the function to remove exrta spaces
                new_name = remove_extra_spaces(new_name)

            #if the new name is valid, save it to the file and greet the user by their new name
            if new_name.lower() == "cancel":
                print("Name change cancelled.")
                return name
            
            #create an instance of the JarvisMemory class
            memory = JarvisMemory()

            #call the save name method to save the user's new name to a file
            memory.save_name(new_name)

            #Javis introduces itself 
            print("Hello! I am Jarvis, your personal assistant.")

            #change the name variable to the new name
            name = new_name

            #Jarvis greets the user by name
            print(f"Nice to meet you, {name}!")
        else:
            print(f"Okay, I will keep your name as {name}.")

     #print space
    print()
    
    return name

    

#function that removes extra spaces from the user's name
def remove_extra_spaces(name):
     # removes any extra spaces in the name
    name = " ".join(name.split())  
    return name

#function to check if the user's name is valid
def is_valid_name(new_name):
    return new_name.strip().replace(" ", "").isalpha()

#function to get the user's feeling
def get_user_feeling():

    #load the user's mood from the file if it exists
    loaded_mood = JarvisMemory().load_mood()

    #check if the loaded mood is not None and is valid, if it is not None, greet the user by mood
    if loaded_mood is not None and loaded_mood != "":
        print(f"Welcome back! I remember you were feeling {loaded_mood} last time we spoke.")

        #print space
        print()

    #asking for the user's feeling
    feeling = input("How are you feeling today? ")

    #print space
    print()

    #make the response lowercase and strip any whitespace
    feeling = feeling.lower().strip()

    #loops through the input until the user enters a valid response
    while feeling == "":
        feeling = input("Please enter how you are feeling today: ")
        feeling = feeling.lower().strip()

    #list of good feeling words
    good_feelings = ["good", "great", "happy", "fantastic", "awesome", "amazing"]

    #list of bad feeling words
    bad_feelings = ["bad", "sad", "not good", "unhappy", "terrible", "awful"]

    #Jarvis responds to the user's feeling
    if "not bad" in feeling:
        print("Glad to hear that!")

        #print space
        print()

    elif "not" in feeling and "good" in feeling:
        print("I'm sorry to hear that. I hope things get better for you soon.")

        #print space
        print()

    elif feeling in bad_feelings or "bad" in feeling or "sad" in feeling or "not good" in feeling or "unhappy" in feeling or "terrible" in feeling or "awful" in feeling:
        print("I'm sorry to hear that. I hope things get better for you soon.")

        #print space
        print()
    elif feeling in good_feelings or "good" in feeling or "great" in feeling or "happy" in feeling or "fantastic" in feeling or "awesome" in feeling or "amazing" in feeling:
        print("Glad to hear that!")

        #print space
        print()
		
    else:
        print("I hope your day gets better!")

        #print space
        print()

    #save the user's mood to a file using the JarvisMemory class
    memory = JarvisMemory()
    memory.save_mood(feeling)

#function so that javis can run basic calculations
def basic_calculator():

    try:
        #ask user for a number
            num1 = float(input("Enter a number: "))

            #space
            print()

            #ask user what math operation they would like to perform
            operation = input("Enter an operation (+, -, *, /, %): ")

            #space
            print()
        
            #ask user for another number
            num2 = float(input("Enter another number: "))

            #space
            print()

    except ValueError:
        print("Please enter a number")
        return
        
     #check if the operation is valid
    while operation not in ["+", "-", "*", "/" , "%"]:
        print("Invalid operation. Please try again.")
        operation = input("Enter an operation (+, -, *, /, %): ")

        #space
        print()
                     
    #do the operation 
    if operation == "+":
        result = num1 + num2
        
    elif operation == "-":
        result = num1 - num2
        
    elif operation == "*":
        result = num1 * num2
        
    elif (operation == "/" or operation == "%") and num2 == 0:
        print("Cant divide by zero")
        return
        
    elif operation == "/":
        result = num1 / num2

    elif operation == "%":
        result = num1 % num2
    else:
        print("Invalid operation. Please try again.")
        
    print(f"The result of {num1} {operation} {num2} is: {result}")

    #space
    print()


def main_menu():
    #gobal variable to hold the user's name
    global name

    #hold the user's choice in a variable
    choice = ""
    
    hello_choices = ["1", "say hello", "hello"]
    joke_choices = ["2", "tell a joke", "joke", "can you tell me a joke", ]
    time_date_choices = ["3", "tell the time", "time", "give me the time", "what time is it", "what is the time", "what's the time", "what's the date", "what is the date", "give me the date", "date"]
    change_name_choices = ["4", "change name", "name"]
    intro_choices = ["5", "introduction","introduce", "who are you", "introduce yourself", "what is your name", "make yourself known"]
    calculator_choices = ["6", "add", "subtract", "multiply", "divide", "remainder", "calculator"]
    exit_choices = ["7", "exit", "quit", "bye", "later", "goodbye"]
    
    while choice not in exit_choices:
        #Javis asks the user what they would like it to do
        display_menu()

         #print space
        print()
    
        #choice variable to store the user's input 
        choice = input("What would you like me to do? ")
    
        #choice is stripped of whitespace and converted to lowercase for comparison
        choice = remove_extra_spaces(choice).lower()

        if choice == "":
            print("Please enter a valid choice." + "\n")
            continue
            
    
        if choice in hello_choices or "hello" in choice:
            say_hello()
    
        elif choice in joke_choices or "joke" in choice:
            tell_joke()
    
        elif choice in time_date_choices or "time" in choice or "date" in choice:
            tell_time_date()
    
        elif choice in change_name_choices or ("name" in choice and "change" in choice):
            name = change_user_name()

        elif choice in intro_choices or "introduce" in choice or "who are you" in choice or "introduce yourself" in choice or "what is your name" in choice or "make yourself known" in choice:
            jarvis_intro()

        elif choice in calculator_choices:
            basic_calculator()
    
        elif choice in exit_choices or "exit" in choice or "quit" in choice or "bye" in choice or "later" in choice or "goodbye" in choice:
            exit_program()
            break
        else:
            print("I didn't understand your choice. Please try again. Please enter numbers 1-7")

    #print space
    print()
        
#main function to run the program
name = get_user_name()
get_user_feeling()
main_menu()


       
        
