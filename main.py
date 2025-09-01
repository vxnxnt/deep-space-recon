import tkinter as tk
from tkinter import ttk

class main_menu:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Deep Space Recon")
        self.root.config(bg="black")

        # Close window if <Escape> key is pressed
        self.root.bind("<Escape>", lambda x: self.root.destroy())

        self.menu()

        self.root.mainloop()

    # Create main menu screen with buttons and a title
    def menu(self):
        self.menu_title = tk.Label(self.root, text="Deep Space Recon", bg="black", fg="white", font=30)
        self.menu_title.pack(pady=150)

        self.button_border = tk.Frame(self.root, highlightbackground = "white", highlightthickness = 1, bd=0)
        self.quit_button_border = self.button_border
        self.play_button_border = self.button_border
        self.play_button = tk.Button(self.button_border, text = 'Play', command=self.reset, padx=50, relief="flat",
                            cursor="trek", fg = 'white', bg = 'black', font=15)
        self.quit_button = tk.Button(self.button_border, text = 'Quit', command=self.root.destroy, padx=50, relief="flat",
                            cursor="pirate", fg = 'white', bg = 'black',font=15)
        self.play_button.pack()
        self.quit_button.pack()
        self.play_button_border.pack()
        self.quit_button_border.pack(pady=100)

    # Remove buttons and their borders if called
    def reset(self):
        self.play_button_border.pack_forget()
        self.quit_button_border.pack_forget()
        self.quit_button.pack_forget()
        self.play_button.pack_forget()
        self.menu_title.pack_forget()

game_inst = main_menu()