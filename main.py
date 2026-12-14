import tkinter as tk 

# Window initialisation 
root = tk.Tk()
root.title("Cyberpunk 2077 Build Planner")
root.geometry("500x500")

# Label creation for testing purposes 

label = tk.Label(root, text = "Test")
label.pack()

# Menu creation 

menubar = tk.Menu(root)
root.config(menu = menubar)
file_menu = tk.Menu(menubar)
file_menu.add_command(
    label = "Exit",
    command = root.destroy,
)

file_menu.add_command(
    label = "Cyberware",
    command = lambda: label.config(text = "Cyberware")
)

file_menu.add_command(
    label = "Character tree",
    command = lambda: label.config(text = "Character tree")
)
file_menu.add_command(
    label = "Inventory",
    command = lambda: label.config(text = "Inventory")
)
file_menu.add_command(
    label = "Profile",
    command = lambda: label.config(text = "Profile")
)
file_menu.add_command(
    label = "Summary",
    command = lambda: label.config(text = "Summary")
)

menubar.add_cascade(
    label = "Menu", 
    menu = file_menu,
    underline = 0
)

# This starts the main GUI event loop 

root.mainloop()