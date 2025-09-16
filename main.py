import tkinter as tk
from tkinter import ttk, messagebox
from database import DatabaseManager
from home import HomePage
from booking import BookingPage
from reservations import ReservationsPage
from edit_reservation import EditReservationPage

class FlightReservationApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("FlySky Reservations")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # Set minimum window size
        self.root.minsize(600, 400)
        
        # Initialize database
        self.db_manager = DatabaseManager()
        
        # Configure styles
        self.setup_styles()
        
        # Current page reference
        self.current_page = None
        
        # Show home page initially
        self.show_home_page()
        
    def setup_styles(self):
        """Configure ttk styles for consistent UI"""
        style = ttk.Style()
        
        # Configure button styles
        style.configure('Primary.TButton', 
                       font=('Arial', 10, 'bold'))
        
        style.configure('Secondary.TButton', 
                       font=('Arial', 9))
        
        # Configure label styles
        style.configure('Title.TLabel', 
                       font=('Arial', 16, 'bold'))
        
        style.configure('Heading.TLabel', 
                       font=('Arial', 12, 'bold'))
    
    def clear_window(self):
        """Clear all widgets from the window"""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def show_home_page(self):
        """Display the home page"""
        self.clear_window()
        self.current_page = HomePage(self.root, self)
    
    def show_booking_page(self):
        """Display the booking page"""
        self.clear_window()
        self.current_page = BookingPage(self.root, self)
    
    def show_reservations_page(self):
        """Display the reservations list page"""
        self.clear_window()
        self.current_page = ReservationsPage(self.root, self)
    
    def show_edit_page(self, reservation_id):
        """Display the edit reservation page"""
        self.clear_window()
        self.current_page = EditReservationPage(self.root, self, reservation_id)
    
    def book_flight(self, reservation_data):
        """Book a new flight"""
        try:
            self.db_manager.create_reservation(reservation_data)
            messagebox.showinfo("Success", "Flight booked successfully!")
            self.show_reservations_page()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to book flight: {str(e)}")
    
    def get_all_reservations(self):
        """Get all reservations from database"""
        return self.db_manager.get_all_reservations()
    
    def get_reservation(self, reservation_id):
        """Get a specific reservation"""
        return self.db_manager.get_reservation(reservation_id)
    
    def update_reservation(self, reservation_id, reservation_data):
        """Update an existing reservation"""
        try:
            self.db_manager.update_reservation(reservation_id, reservation_data)
            messagebox.showinfo("Success", "Reservation updated successfully!")
            self.show_reservations_page()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update reservation: {str(e)}")
    
    def delete_reservation(self, reservation_id):
        """Delete a reservation"""
        try:
            result = messagebox.askyesno("Confirm Delete", 
                                       "Are you sure you want to delete this reservation?")
            if result:
                self.db_manager.delete_reservation(reservation_id)
                messagebox.showinfo("Success", "Reservation deleted successfully!")
                self.show_reservations_page()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to delete reservation: {str(e)}")
    
    def run(self):
        """Start the application"""
        self.root.mainloop()
    
    def __del__(self):
        """Clean up database connection"""
        if hasattr(self, 'db_manager'):
            self.db_manager.close()

if __name__ == "__main__":
    app = FlightReservationApp()
    app.run()