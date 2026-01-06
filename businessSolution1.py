from tkinter import *
#need to install on all machines
from tkmacosx import Button

# Create the main window
root = Tk()
root.title("Note Up!")

#Set size of window
root.geometry("350x150")

# Create buttons
english_button = Button(root, text="English Notes", background='red')
math_button = Button(root,text="Math notes",background='blue')
todo_button = Button(root, text="To Do", background='grey')
create_button = Button(root, text="Create New", background='pink')

#textbox
text = Text(root,height=15)


#Add a label
label = Label(root, text="Notes:")

# Place widgets in window (with pack function!)
label.grid()
english_button.grid()
math_button.grid()
todo_button.grid()
create_button.grid()
text.grid()

# Start the GUI event loop
root.mainloop()
