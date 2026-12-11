
class JarvisMemory:
    #method to save the user's name to a file
    def save_name(self, name):
        #create a filed called jarvis_memory.txt in the current directory
        with open("jarvis_memory.txt", "w") as file:
            file.write(f"{name}\n")

    # method to retrieve the user's name from the file
    def load_name(self):
        try:
            #open the file in read mode and read the name from it
            with open("jarvis_memory.txt", "r") as file:
                name = file.read().strip()
                #returns the name
                return name
        except FileNotFoundError:
            return None

    #method to save the user's mood
    def save_mood(self, mood):
        #takes the mood that the user inputs and saves it.
        with open("jarvis_mood.txt", "w") as file:
            file.write(f"{mood}\n")

    #method to load the user's mood
    def load_mood(self):
        try:
            #open the file and read the file to get the mood
            with open("jarvis_mood.txt", "r") as file:
                mood = file.read().strip()

                #return the mood
                return mood
            
        except FileNotFoundError:

            #if the file is not found, return None
            return None