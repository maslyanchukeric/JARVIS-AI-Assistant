
class JarvisMemory:
    #method to save the user's name to a file
    def save_name(self, name):
        #create a filed called jarvis_memory.txt in the current directory
        with open("jarvis_memory.txt", "w") as file:
            file.write(name)

    # method to retrieve the user's name from the file
    def load_name(self):
        try:
            #open the file in read mode and read the name from it
            with open("jarvis_memory.txt", "r") as file:
                name = file.read()
                #returns the name
                return name
        except FileNotFoundError:
            return None