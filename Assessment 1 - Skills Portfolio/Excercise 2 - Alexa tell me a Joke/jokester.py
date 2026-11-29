import tkinter as tk
import random

# Variables

setup = None
punchline = None
error = False

# Fetch attempt

try:
    with open('Excercise 2 - Alexa tell me a Joke/randomJokes.txt', encoding="utf-8") as file_handler: #If ran from the root folder
        # encoding="utf-8" added to handle special characters used in the band joke
        contents = file_handler.readlines() # readlines turns every line in the file into a list
except FileNotFoundError:
    try:
        with open('randomJokes.txt', encoding="utf-8") as file_handler: #If ran from this folder
            contents = file_handler.readlines()
    except FileNotFoundError:
        error = True # Sets error to true so it can be displayed later when the GUI is created
        
# Functions

def setup_punchline():
    joke = random.choice(contents)
    return joke.split('?')[0] + '?', joke.split('?')[1] #first split is the setup with a question mark added since it is removed, second split is the punchline

def display_setup():
    global setup, punchline #declares punchline as well so the correct punchline can be used in display_punchline() later
    setup, punchline = setup_punchline()
    telljoke.config(text="Skip Joke") # changes name to reflect purpose before punchline is given
    jokesetup.config(text=f"{setup}") # displays the setup on the top label
    jokepunchline.config(text="") # clears the previous punchline
    showpunchline.config(state="normal") # enables the punchline button 

def display_punchline():
    jokepunchline.config(text=f"{punchline}") #displays the punchline on the bottom label
    showpunchline.config(state="disabled") # disables the punchline button after its been displayed
    telljoke.config(text="Next Joke") # Instead of having a seperate button for next joke, the same button is renamed and fulfills the same function

# GUI

# Create window
root = tk.Tk()
root.title("Jokester")
root.geometry("400x600")
root.configure(bg='white') # bg set the same color as the bg of labels

# Labels
jokesetup = tk.Label(root, text="",
   font=("Arial", 12), bg="white", fg="black", wraplength=300) # text wraps so it doesn't go off the label
jokesetup.place(x=50, y=50, width=300, height=100)

jokepunchline = tk.Label(root, text="",
   font=("Arial", 12), bg="white", fg="black", wraplength=300)
jokepunchline.place(x=50, y=150, width=300, height=100)

# Buttons
showpunchline = tk.Button(root, text="Show Punchline", font=("Arial", 12, "bold"), bg="#008bd6", state="disabled", command=lambda: display_punchline()) #disabled by default so it can't be pressed before a punchline is generated
showpunchline.place(x=125, y=300, width=160, height=60)

telljoke = tk.Button(root, text="Alexa, tell me a joke", font=("Arial", 12, "bold"), bg="#008bd6", command=lambda: display_setup())
telljoke.place(x=105, y=400, width=200, height=60)

quit_button = tk.Button(root, text="Quit", font=("Arial", 12, "bold"), bg="#008bd6" , command=root.destroy)
quit_button.place(x=125, y=500, width=160, height=60)

# error is handled after GUI so it can edit GUI elements
if error == True:
    jokesetup.config(text="randomJokes.txt file not found. Make sure you're running the program from the correct directory.")
    telljoke.config(state="disabled") # disabling telljoke on startup renders the program useless as running display_setup() is required to enable showpunchline

# run window
root.mainloop()