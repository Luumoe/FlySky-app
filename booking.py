import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, date
import re

class BookingPage:
    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        self.form_vars = {}
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the booking page UI"""
        # Configure grid weights
        self.parent.grid_rowconfigure(0, weight=1)
        self.parent.grid_columnconfigure(0, weight=1)
        
        # Main container
        main_frame = ttk.Frame(self.parent, padding="20")
        main_frame.grid(row=0, column=0, sticky="nsew")
        main_frame.grid_columnconfigure(0, weight=1)
        
        # Header
        self.create_header(main_frame)
        
        # Booking form
        self.create_form(main_frame)
        
        # Buttons
        self.create_buttons(main_frame)
    
    def create_header(self, parent):
        """Create the header section"""
        header_frame = ttk.Frame(parent)
        header_frame.grid(row=0, column=0, pady=(0, 30), sticky="ew")
        header_frame.grid_columnconfigure(0, weight=1)
        
        # Title
        title_label = ttk.Label(header_frame, text="Book a Flight", 
                               style="Title.TLabel", foreground="#1E88E5")
        title_label.grid(row=0, column=0)
        
        # Subtitle
        subtitle_label = ttk.Label(header_frame, 
                                 text="Fill in the details below to make your reservation",
                                 font=("Arial", 11), foreground="#666666")
        subtitle_label.grid(row=1, column=0, pady=(5, 0))
    
    def create_form(self, parent):
        """Create the booking form"""
        # Form container
        form_frame = ttk.LabelFrame(parent, text="Flight Details", padding="20")
        form_frame.grid(row=1, column=0, sticky="ew", pady=(0, 20))
        form_frame.grid_columnconfigure(1, weight=1)
        
        # Form fields
        fields = [
            ("Full Name", "name", "text"),
            ("Flight Number", "flight_number", "text"),
            ("Departure", "departure", "text"),
            ("Destination", "destination", "text"),
            ("Date", "date", "date"),
            ("Seat Number", "seat_number", "text")
        ]
        
        for i, (label_text, var_name, field_type) in enumerate(fields):
            self.create_form_field(form_frame, i, label_text, var_name, field_type)
    
    def create_form_field(self, parent, row, label_text, var_name, field_type):
        """Create a single form field"""
        # Label
        label = ttk.Label(parent, text=label_text + ":", font=("Arial", 10, "bold"))
        label.grid(row=row, column=0, sticky="w", pady=5, padx=(0, 10))
        
        # Input field
        if field_type == "text":
            self.form_vars[var_name] = tk.StringVar()
            entry = ttk.Entry(parent, textvariable=self.form_vars[var_name], 
                             font=("Arial", 10), width=30)
            entry.grid(row=row, column=1, sticky="w", pady=5)
            
            # Add placeholder-like behavior
            if var_name == "name":
                entry.insert(0, "Enter your full name")
                entry.bind("<FocusIn>", lambda e: self.clear_placeholder(e, "Enter your full name"))
                entry.bind("<FocusOut>", lambda e: self.add_placeholder(e, "Enter your full name"))
            elif var_name == "flight_number":
                entry.insert(0, "e.g. AA123, DL456")
                entry.bind("<FocusIn>", lambda e: self.clear_placeholder(e, "e.g. AA123, DL456"))
                entry.bind("<FocusOut>", lambda e: self.add_placeholder(e, "e.g. AA123, DL456"))
            elif var_name == "departure":
                entry.insert(0, "e.g. New York, JFK")
                entry.bind("<FocusIn>", lambda e: self.clear_placeholder(e, "e.g. New York, JFK"))
                entry.bind("<FocusOut>", lambda e: self.add_placeholder(e, "e.g. New York, JFK"))
            elif var_name == "destination":
                entry.insert(0, "e.g. London, LHR")
                entry.bind("<FocusIn>", lambda e: self.clear_placeholder(e, "e.g. London, LHR"))
                entry.bind("<FocusOut>", lambda e: self.add_placeholder(e, "e.g. London, LHR"))
            elif var_name == "seat_number":
                entry.insert(0, "e.g. 12A, 15B")
                entry.bind("<FocusIn>", lambda e: self.clear_placeholder(e, "e.g. 12A, 15B"))
                entry.bind("<FocusOut>", lambda e: self.add_placeholder(e, "e.g. 12A, 15B"))
        
        elif field_type == "date":
            self.form_vars[var_name] = tk.StringVar()
            entry = ttk.Entry(parent, textvariable=self.form_vars[var_name], 
                             font=("Arial", 10), width=30)
            entry.grid(row=row, column=1, sticky="w", pady=5)
            
            # Add date placeholder
            entry.insert(0, "YYYY-MM-DD")
            entry.bind("<FocusIn>", lambda e: self.clear_placeholder(e, "YYYY-MM-DD"))
            entry.bind("<FocusOut>", lambda e: self.add_placeholder(e, "YYYY-MM-DD"))
            
            # Add date validation on key release
            entry.bind("<KeyRelease>", self.validate_date_format)
    
    def clear_placeholder(self, event, placeholder_text):
        """Clear placeholder text when field gets focus"""
        widget = event.widget
        if widget.get() == placeholder_text:
            widget.delete(0, tk.END)
            widget.configure(foreground='black')
    
    def add_placeholder(self, event, placeholder_text):
        """Add placeholder text when field loses focus and is empty"""
        widget = event.widget
        if not widget.get():
            widget.insert(0, placeholder_text)
            widget.configure(foreground='grey')
    
    def validate_date_format(self, event):
        """Validate date format as user types"""
        widget = event.widget
        date_text = widget.get()
        
        # Skip validation for placeholder text
        if date_text == "YYYY-MM-DD":
            return
        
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
        button_frame.grid_columnconfigure(0, weight=1)
        button_frame.grid_columnconfigure(1, weight=1)
        
        # Cancel button
        cancel_btn = ttk.Button(button_frame, text="Cancel", 
                               command=self.app.show_home_page,
                               style="Secondary.TButton")
        cancel_btn.grid(row=0, column=0, sticky="w", padx=(0, 10))
        
        # Book flight button
        book_btn = ttk.Button(button_frame, text="Book Flight", 
                             command=self.book_flight,
                             style="Primary.TButton")
        book_btn.grid(row=0, column=1, sticky="e")
    
    def validate_form(self):
        """Validate form data"""
        errors = []
        
        # Get form data
        data = {}
        placeholders = {
            "name": "Enter your full name",
            "flight_number": "e.g. AA123, DL456",
            "departure": "e.g. New York, JFK",
            "destination": "e.g. London, LHR",
            "date": "YYYY-MM-DD",
            "seat_number": "e.g. 12A, 15B"
        }
        
        for field, var in self.form_vars.items():
            value = var.get().strip()
            
            # Check if field is empty or contains placeholder text
            if not value or value == placeholders.get(field, ""):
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
    
    def book_flight(self):
        """Handle flight booking"""
        data, errors = self.validate_form()
        
        if errors:
            error_message = "Please correct the following errors:\n\n" + "\n".join(f"• {error}" for error in errors)
            messagebox.showerror("Validation Error", error_message)
            return
        
        # Confirm booking
        confirm_message = (
            f"Please confirm your flight booking:\n\n"
            f"Name: {data['name']}\n"
            f"Flight: {data['flight_number']}\n"
            f"From: {data['departure']}\n"
            f"To: {data['destination']}\n"
            f"Date: {data['date']}\n"
            f"Seat: {data['seat_number']}\n\n"
            f"Do you want to proceed with this booking?"
        )
        
        if messagebox.askyesno("Confirm Booking", confirm_message):
            # Book the flight through the app
            self.app.book_flight(data)

# Test the booking page
if __name__ == "__main__":
    class MockApp:
        def show_home_page(self):
            print("Navigate to home page")
        
        def book_flight(self, data):
            print(f"Booking flight with data: {data}")
    
    root = tk.Tk()
    root.title("FlySky Reservations - Book Flight")
    root.geometry("800x600")
    
    app = MockApp()
    booking_page = BookingPage(root, app)
    
    root.mainloop()