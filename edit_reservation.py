import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, date
import re

class EditReservationPage:
    def __init__(self, parent, app, reservation_id):
        self.parent = parent
        self.app = app
        self.reservation_id = reservation_id
        self.form_vars = {}
        self.reservation_data = None
        self.setup_ui()
        self.load_reservation_data()
    
    def setup_ui(self):
        """Setup the edit reservation page UI"""
        # Configure grid weights
        self.parent.grid_rowconfigure(0, weight=1)
        self.parent.grid_columnconfigure(0, weight=1)
        
        # Main container
        main_frame = ttk.Frame(self.parent, padding="20")
        main_frame.grid(row=0, column=0, sticky="nsew")
        main_frame.grid_columnconfigure(0, weight=1)
        
        # Header
        self.create_header(main_frame)
        
        # Edit form
        self.create_form(main_frame)
        
        # Buttons
        self.create_buttons(main_frame)
    
    def create_header(self, parent):
        """Create the header section"""
        header_frame = ttk.Frame(parent)
        header_frame.grid(row=0, column=0, pady=(0, 30), sticky="ew")
        header_frame.grid_columnconfigure(0, weight=1)
        
        # Title
        title_label = ttk.Label(header_frame, text=f"Edit Reservation #{self.reservation_id}", 
                               style="Title.TLabel", foreground="#1E88E5")
        title_label.grid(row=0, column=0)
        
        # Subtitle
        subtitle_label = ttk.Label(header_frame, 
                                 text="Update the details below to modify your reservation",
                                 font=("Arial", 11), foreground="#666666")
        subtitle_label.grid(row=1, column=0, pady=(5, 0))
    
    def create_form(self, parent):
        """Create the edit form"""
        # Form container
        form_frame = ttk.LabelFrame(parent, text="Flight Details", padding="20")
        form_frame.grid(row=1, column=0, sticky="ew", pady=(0, 20))
        form_frame.grid_columnconfigure(1, weight=1)
        
        # Form fields
        fields = [
            ("Full Name", "name"),
            ("Flight Number", "flight_number"),
            ("Departure", "departure"),
            ("Destination", "destination"),
            ("Date", "date"),
            ("Seat Number", "seat_number")
        ]
        
        for i, (label_text, var_name) in enumerate(fields):
            self.create_form_field(form_frame, i, label_text, var_name)
    
    def create_form_field(self, parent, row, label_text, var_name):
        """Create a single form field"""
        # Label
        label = ttk.Label(parent, text=label_text + ":", font=("Arial", 10, "bold"))
        label.grid(row=row, column=0, sticky="w", pady=5, padx=(0, 10))
        
        # Input field
        self.form_vars[var_name] = tk.StringVar()
        entry = ttk.Entry(parent, textvariable=self.form_vars[var_name], 
                         font=("Arial", 10), width=30)
        entry.grid(row=row, column=1, sticky="w", pady=5)
        
        # Add validation for date field
        if var_name == "date":
            entry.bind("<KeyRelease>", self.validate_date_format)
    
    def validate_date_format(self, event):
        """Validate date format as user types"""
        widget = event.widget
        date_text = widget.get()
        
        # Check if it matches YYYY-MM-DD pattern
        date_pattern = r'^\d{4}-\d{2}-\d{2}$'
        if re.match(date_pattern, date_text):
            widget.configure(foreground='green')
        elif date_text:
            widget.configure(foreground='red')
        else:
            widget.configure(foreground='black')
    
    def create_buttons(self, parent):
        """Create action buttons"""
        button_frame = ttk.Frame(parent)
        button_frame.grid(row=2, column=0, sticky="ew")
        button_frame.grid_columnconfigure(1, weight=1)
        
        # Left side buttons (destructive actions)
        left_buttons = ttk.Frame(button_frame)
        left_buttons.grid(row=0, column=0, sticky="w")
        
        # Delete button
        delete_btn = ttk.Button(left_buttons, text="🗑 Delete Reservation", 
                               command=self.delete_reservation,
                               style="Secondary.TButton")
        delete_btn.grid(row=0, column=0, padx=(0, 20))
        
        # Right side buttons
        right_buttons = ttk.Frame(button_frame)
        right_buttons.grid(row=0, column=1, sticky="e")
        
        # Cancel button
        cancel_btn = ttk.Button(right_buttons, text="Cancel", 
                               command=self.app.show_reservations_page,
                               style="Secondary.TButton")
        cancel_btn.grid(row=0, column=0, padx=(0, 10))
        
        # Update button
        update_btn = ttk.Button(right_buttons, text="Update Reservation", 
                               command=self.update_reservation,
                               style="Primary.TButton")
        update_btn.grid(row=0, column=1)
    
    def load_reservation_data(self):
        """Load existing reservation data into the form"""
        try:
            self.reservation_data = self.app.get_reservation(self.reservation_id)
            
            if not self.reservation_data:
                messagebox.showerror("Error", "Reservation not found!")
                self.app.show_reservations_page()
                return
            
            # Fill form with existing data
            # Data structure: (id, name, flight_number, departure, destination, date, seat_number, created_at)
            field_mapping = {
                'name': 1,
                'flight_number': 2,
                'departure': 3,
                'destination': 4,
                'date': 5,
                'seat_number': 6
            }
            
            for field, index in field_mapping.items():
                if field in self.form_vars:
                    self.form_vars[field].set(self.reservation_data[index])
        
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load reservation data: {str(e)}")
            self.app.show_reservations_page()
    
    def validate_form(self):
        """Validate form data"""
        errors = []
        data = {}
        
        # Get form data
        for field, var in self.form_vars.items():
            value = var.get().strip()
            
            if not value:
                errors.append(f"{field.replace('_', ' ').title()} is required")
            else:
                data[field] = value
        
        # Specific field validations
        if 'name' in data:
            if len(data['name']) < 2:
                errors.append("Full name must be at least 2 characters long")
        
        if 'flight_number' in data:
            # Flight number should be alphanumeric
            if not re.match(r'^[A-Z0-9]+$', data['flight_number'].upper()):
                errors.append("Flight number should contain only letters and numbers")
            else:
                data['flight_number'] = data['flight_number'].upper()
        
        if 'date' in data:
            # Validate date format and that it's not in the past
            try:
                flight_date = datetime.strptime(data['date'], '%Y-%m-%d').date()
                today = date.today()
                if flight_date < today:
                    errors.append("Flight date cannot be in the past")
            except ValueError:
                errors.append("Date must be in YYYY-MM-DD format")
        
        if 'seat_number' in data:
            # Seat number validation (e.g., 12A, 15B)
            if not re.match(r'^\d{1,2}[A-F]$', data['seat_number'].upper()):
                errors.append("Seat number must be in format like 12A, 15B")
            else:
                data['seat_number'] = data['seat_number'].upper()
        
        return data, errors
    
    def update_reservation(self):
        """Handle reservation update"""
        data, errors = self.validate_form()
        
        if errors:
            error_message = "Please correct the following errors:\n\n" + "\n".join(f"• {error}" for error in errors)
            messagebox.showerror("Validation Error", error_message)
            return
        
        # Check if any data has changed
        if self.reservation_data:
            original_data = {
                'name': self.reservation_data[1],
                'flight_number': self.reservation_data[2],
                'departure': self.reservation_data[3],
                'destination': self.reservation_data[4],
                'date': self.reservation_data[5],
                'seat_number': self.reservation_data[6]
            }
            
            if data == original_data:
                messagebox.showinfo("No Changes", "No changes were made to the reservation.")
                return
        
        # Confirm update
        confirm_message = (
            f"Please confirm the updates to reservation #{self.reservation_id}:\n\n"
            f"Name: {data['name']}\n"
            f"Flight: {data['flight_number']}\n"
            f"From: {data['departure']}\n"
            f"To: {data['destination']}\n"
            f"Date: {data['date']}\n"
            f"Seat: {data['seat_number']}\n\n"
            f"Do you want to save these changes?"
        )
        
        if messagebox.askyesno("Confirm Update", confirm_message):
            # Update the reservation through the app
            self.app.update_reservation(self.reservation_id, data)
    
    def delete_reservation(self):
        """Handle reservation deletion"""
        if not self.reservation_data:
            return
        
        # Show detailed confirmation
        reservation_info = (
            f"Reservation #{self.reservation_id}\n"
            f"Name: {self.reservation_data[1]}\n"
            f"Flight: {self.reservation_data[2]}\n"
            f"From: {self.reservation_data[3]} to {self.reservation_data[4]}\n"
            f"Date: {self.reservation_data[5]}\n"
            f"Seat: {self.reservation_data[6]}\n\n"
            f"This action cannot be undone. Are you sure you want to delete this reservation?"
        )
        
        if messagebox.askyesno("Confirm Deletion", reservation_info):
            # Delete the reservation through the app
            self.app.delete_reservation(self.reservation_id)

# Test the edit reservation page
if __name__ == "__main__":
    class MockApp:
        def show_reservations_page(self):
            print("Navigate to reservations page")
        
        def get_reservation(self, reservation_id):
            # Mock reservation data
            return (1, "John Doe", "AA123", "New York", "London", "2024-12-25", "12A", "2024-09-16 10:30:00")
        
        def update_reservation(self, reservation_id, data):
            print(f"Update reservation {reservation_id} with data: {data}")
        
        def delete_reservation(self, reservation_id):
            print(f"Delete reservation {reservation_id}")
    
    root = tk.Tk()
    root.title("FlySky Reservations - Edit Reservation")
    root.geometry("800x600")
    
    app = MockApp()
    edit_page = EditReservationPage(root, app, 1)
    
    root.mainloop()