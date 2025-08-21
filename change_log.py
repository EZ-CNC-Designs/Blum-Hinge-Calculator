import tkinter as tk
from tkinter import ttk, messagebox

class ChangeLog(tk.Tk):
    """Change log window."""
    def __init__(self):
        super().__init__()

    def open_change_log(self):
            # Change log window to display the changes that were made to the program.
            change_log = tk.Toplevel(self)
            change_log.title("Change Log")

            change_log_label = ttk.Label(change_log, font=("Arial", 10), text="Build 100 (Feb. 6, 2024)"
                                        "\n -Initial calculator implemented."

                                        "\n\nBuild 101 (Mar. 28, 2024)"
                                        "\n  -Widgets updated for a modernized look."
                                        '\n  -Added "Help Menu" feature.'
                                        '\n  -Added "Change Log" feature.'
                                        '\n  -Increased font size for readability.'

                                        "\n\nDeveloped by Ezra Schier -Feb, 2024")
            change_log_label.pack(padx=10, pady=10)