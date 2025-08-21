import tkinter as tk
from tkinter import ttk, messagebox
from change_log import ChangeLog
from help_menu import HelpMenu

class DoorHingeCalculatorMain(tk.Tk):
    """Main application class."""
    def __init__(self):
        super().__init__()
        # Title to be displayed on top of window.
        self.title("Door Hinge Calculator - Build 101")
        # Minimum screen size.
        self.minsize(500,250)

        # Dictionary of typ. materials and material weights.
        self.materials = {
            "50 lbs.": 0.0107,
            "60 lbs.": 0.0128,
            "70 lbs. (Plywood)": 0.0149,
            "80 lbs.": 0.0170,
            "90 lbs. (Particle Board)": 0.0191,
            "100 lbs. (MDF)": 0.0212,
            "110 lbs.": 0.0234,
            "120 lbs.": 0.0255}
        
        # Initialize and configure widgets.
        self.create_widgets()
        
    def create_widgets(self):
        """Create and layout widgets."""
        self.top_label = ttk.Label(text="Hello Trimpac Cabinetmaker!"
                                  "\nEnter the information about your cabinet door below.", font=("Arial", 10))
        self.top_label.pack(pady=5, padx=5)

        self.material_label = ttk.Label(text="Material:", font=("Arial", 10))
        self.material_label.pack(pady=5)

        self.material_combobox = ttk.Combobox(self, values=list(self.materials.keys()))
        self.material_combobox.pack(pady=5, padx=10)
        self.material_combobox.set("90 lbs. (Particle Board)")

        self.door_width_label = ttk.Label(text="Door Width (Inches):", font=("Arial", 10))
        self.door_width_label.pack(pady=5)

        self.door_width_entry = ttk.Entry(font=("Arial", 10))
        self.door_width_entry.pack(pady=5)

        self.door_height_label = ttk.Label(text="Door Height (Inches):", font=("Arial", 10))
        self.door_height_label.pack(pady=5)

        self.door_height_entry = ttk.Entry(font=("Arial", 10))
        self.door_height_entry.pack(padx=5)

        self.door_calculation_button = ttk.Button(text="Calculate Hinges", command=self.door_specs)
        self.door_calculation_button.pack(padx=5, pady=5)

        self.door_specs_label = ttk.Label(self, text="", font=("Arial", 10))
        self.door_specs_label.pack()

        self.hinge_qty_label = ttk.Label(self, text="", font=("Arial", 12))
        self.hinge_qty_label.pack()

        self.help_button = ttk.Button(text="Help Menu", command=self.open_help_menu)
        self.help_button.pack(side="left", padx=5, pady=5)

        self.change_log_button = ttk.Button(text="Change Log", command=self.open_change_log)
        self.change_log_button.pack(side="right", padx=5, pady=5)

    def door_specs(self):
        try:
            # Get the door dimensions and selected material
            door_width = float(self.door_width_entry.get())
            door_height = float(self.door_height_entry.get())
            selected_material = self.material_combobox.get()

            # Get the weight multiplier for the selected material
            lbs_cubic_inch = self.materials[selected_material]

            # Calculate the door weight
            door_weight = lbs_cubic_inch * door_width * door_height
            
            # Display the door specs
            self.door_specs_label.config(text=f"Door Specs:\nWidth: {door_width}\"\nHeight: {door_height}\"\nWeight: {door_weight:.2f} lbs.")

            # Calculate the number of hinges required based on the weight and height of the door.
            hinge_qty = self.calculate_hinge_quantity(door_width, door_height, door_weight)
            
            if hinge_qty == 0:  # If hinge quantity is zero, display error message.
                messagebox.showerror("Error", "Door configuration is not recommended. Please adjust the dimensions"
                                     " or consult your drafting expert to redesign the door.")
            else:
                self.hinge_qty_label.config(text=f"Hinge Quantity: {hinge_qty}")
                
        except ValueError:
            self.door_specs_label.config(text="Invalid input. Please enter valid numbers.")

    def calculate_hinge_quantity(self, width, height, weight):
        # Initial hinge quantity set to 0.
        hinge_qty = 0

        # Calculate hinge quantity based on the weight and width of the door.
        if width > 23.5 and width < 26:
            hinge_qty += 1

        if height >= 82.5 or weight >= 37.5:
            hinge_qty += 5
        elif height >= 59 or weight >= 26.5:
            hinge_qty += 4
        elif height >= 29.5 or weight >= 13.2:
            hinge_qty += 3
        elif height >= 10:
            hinge_qty += 2

        if width > 26 or width < 10 or height < 10 or height >= 98.5 or weight >= 48.5:
            hinge_qty = 0

        return hinge_qty
    
    def open_help_menu(self):
        help_menu = HelpMenu()
        help_menu.open_help_menu()

    def open_change_log(self):
        change_log = ChangeLog()
        change_log.open_change_log()

if __name__ == "__main__":
    # Create an instance of the program with a main loop.
    app = DoorHingeCalculatorMain()
    app.mainloop()