import tkinter as tk
from tkinter import ttk, messagebox

class HelpMenu(tk.Toplevel):
    """Main application class."""
    def __init__(self, parent):
        super().__init__(parent)
        self.title('Help Menu')
        self.geometry("400x300")
        self.resizable(False,False)
        self.open_help_menu()

    def open_help_menu(self):
        # Help window with instructions on how to use the program.
        help_label = ttk.Label(self, font=("Arial", 10), text="1.) Select the material."
                            '\n  -Weights are reference to what a 3/4" x 48" x 96" sheet weighs.'
                            "\n2.) Insert the width of the door (in inches)."
                            "\n3.) Insert the height of the door (in inches)."
                            '\n4.) Press the button "Calculate Hinges" to see the results.'
    
                            "\n\nHinge quantity is based on Blum's recommendations as follows:"
                            '\n  -Doors weighing 8.8-13.2 lbs. or doors less than 29 1/2" in height receive 2 hinges.'
                            '\n  -Doors weighing 13.2-26.5 lbs. or doors 29 1/2-59" in height receive 3 hinges.'
                            '\n  -Doors weighing 26.5-37.5 lbs. or doors 59"-82 1/2" in height receive 4 hinges.'
                            '\n  -Doors weighing 37.5-48.5 lbs. or doors 82 1/2"-98 1/2" in height receive 5 hinges.'
                            '\n  -Doors exceeding 23 1/2" in width receive an additional hinge.'

                            '\n\n*Doors exceeding these heights, weights, or widths greater than 26" will result in an error.*'

                            "\n\n*If a door height suggests 2 hinges and the weight suggests 3 hinges, the calculator will"
                            "\nalways go with the greater hinge quantity number.*"

                            "\n\n*This program is for general guidance and good judgement is needed to determine if a"
                            "\ndifferent hinge quantity seems to be more appropriate than what is calculated.*"

                            "\n\n*Do not copy the program file. Instead, make a shortcut to the program. Any future"
                            "\nupdates will not be applied to copied files.*"

                            "\n\n*Report any program crashes to an Admin with documention of what caused the crash.*"

                            "\n\n*Reference for Blum's recommendations: https://ea.blum.com/en/number-of-hinges/*")
        help_label.pack(padx=10, pady=10)