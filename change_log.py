import tkinter as tk
from tkinter import ttk, messagebox

class ChangeLog(tk.Toplevel):
    """Change log window."""
    def __init__(self, parent):
        super().__init__(parent)
        self.title('Change Log')
        self.geometry("400x300")
        self.resizable(False,False)
        self.open_change_log()
        

    def open_change_log(self):
            # Change log window to display the changes that were made to the program.
           
            change_log_label = ttk.Label(self, font=("Arial", 10), text="Build 100 (Feb. 6, 2024)"
                                        "\n -Initial calculator implemented."

                                        "\n\nBuild 101 (Mar. 28, 2024)"
                                        "\n  -Widgets updated for a modernized look."
                                        '\n  -Added "Help Menu" feature.'
                                        '\n  -Added "Change Log" feature.'
                                        '\n  -Increased font size for readability.'

                                        "\n\nDeveloped by Ezra Schier -Feb, 2024")
            change_log_label.pack(padx=10, pady=10)