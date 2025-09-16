import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

class ReservationsPage:
    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        self.tree = None
        self.search_var = tk.StringVar()
        self.setup_ui()
        self.load_reservations()
    
    def setup_ui(self):
        """Setup the reservations page UI"""
        # Configure grid weights
        self.parent.grid_rowconfigure(0, weight=1)
        self.parent.grid_columnconfigure(0, weight=1)
        
        # Main container
        main_frame = ttk.Frame(self.parent, padding="20")
        main_frame.grid(row=0, column=0, sticky="nsew")
        main_frame.grid_rowconfigure(2, weight=1)
        main_frame.grid_columnconfigure(0, weight=1)
        
        # Header
        self.create_header(main_frame)
        
        # Search and controls
        self.create_controls(main_frame)
        
        # Reservations table
        self.create_table(main_frame)
        
        # Buttons
        self.create_buttons(main_frame)
    
    def create_header(self, parent):
        """Create the header section"""
        header_frame = ttk.Frame(parent)
        header_frame.grid(row=0, column=0, pady=(0, 20), sticky="ew")
        header_frame.grid_columnconfigure(0, weight=1)
        
        # Title
        title_label = ttk.Label(header_frame, text="Your Reservations", 
                               style="Title.TLabel", foreground="#1E88E5")
        title_label.grid(row=0, column=0)
        
        # Subtitle
        subtitle_label = ttk.Label(header_frame, 
                                 text="Manage your existing reservations, view details, edit or cancel if needed",
                                 font=("Arial", 11), foreground="#666666")
        subtitle_label.grid(row=1, column=0, pady=(5, 0))
    
    def create_controls(self, parent):
        """Create search and control section"""
        controls_frame = ttk.Frame(parent)
        controls_frame.grid(row=1, column=0, sticky="ew", pady=(0, 20))
        controls_frame.grid_columnconfigure(1, weight=1)
        
        # Search label
        search_label = ttk.Label(controls_frame, text="Search:")
        search_label.grid(row=0, column=0, padx=(0, 10), sticky="w")
        
        # Search entry
        search_entry = ttk.Entry(controls_frame, textvariable=self.search_var, 
                                font=("Arial", 10), width=30)
        search_entry.grid(row=0, column=1, sticky="w", padx=(0, 10))
        search_entry.bind("<KeyRelease>", self.on_search)
        
        # Search button
        search_btn = ttk.Button(controls_frame, text="Search", 
                               command=self.search_reservations,
                               style="Secondary.TButton")
        search_btn.grid(row=0, column=2, padx=(0, 10))
        
        # Clear search button
        clear_btn = ttk.Button(controls_frame, text="Clear", 
                              command=self.clear_search,
                              style="Secondary.TButton")
        clear_btn.grid(row=0, column=3, padx=(0, 20))
        
        # Book new flight button
        new_booking_btn = ttk.Button(controls_frame, text="Book New Flight", 
                                    command=self.app.show_booking_page,
                                    style="Primary.TButton")
        new_booking_btn.grid(row=0, column=4, sticky="e")
    
    def create_table(self, parent):
        """Create the reservations table"""
        # Table frame
        table_frame = ttk.Frame(parent)
        table_frame.grid(row=2, column=0, sticky="nsew", pady=(0, 20))
        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)
        
        # Treeview with scrollbars
        columns = ("ID", "Name", "Flight", "Departure", "Destination", "Date", "Seat", "Created")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        # Configure column headings and widths
        column_config = {
            "ID": {"width": 50, "anchor": "center"},
            "Name": {"width": 150, "anchor": "w"},
            "Flight": {"width": 80, "anchor": "center"},
            "Departure": {"width": 120, "anchor": "w"},
            "Destination": {"width": 120, "anchor": "w"},
            "Date": {"width": 100, "anchor": "center"},
            "Seat": {"width": 60, "anchor": "center"},
            "Created": {"width": 120, "anchor": "center"}
        }
        
        for col, config in column_config.items():
            self.tree.heading(col, text=col)
            self.tree.column(col, width=config["width"], anchor=config["anchor"])
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(table_frame, orient="horizontal", command=self.tree.xview)
        
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Grid layout
        self.tree.grid(row=0, column=0, sticky="nsew")
        v_scrollbar.grid(row=0, column=1, sticky="ns")
        h_scrollbar.grid(row=1, column=0, sticky="ew")
        
        # Bind double-click to edit
        self.tree.bind("<Double-1>", self.on_double_click)
        
        # Configure alternating row colors
        self.tree.tag_configure("oddrow", background="#f0f0f0")
        self.tree.tag_configure("evenrow", background="#ffffff")
    
    def create_buttons(self, parent):
        """Create action buttons"""
        button_frame = ttk.Frame(parent)
        button_frame.grid(row=3, column=0, sticky="ew")
        button_frame.grid_columnconfigure(0, weight=1)
        
        # Left side buttons
        left_buttons = ttk.Frame(button_frame)
        left_buttons.grid(row=0, column=0, sticky="w")
        
        # Home button
        home_btn = ttk.Button(left_buttons, text="← Home", 
                             command=self.app.show_home_page,
                             style="Secondary.TButton")
        home_btn.grid(row=0, column=0, padx=(0, 10))
        
        # Refresh button
        refresh_btn = ttk.Button(left_buttons, text="🔄 Refresh", 
                                command=self.load_reservations,
                                style="Secondary.TButton")
        refresh_btn.grid(row=0, column=1, padx=(0, 10))
        
        # Right side buttons
        right_buttons = ttk.Frame(button_frame)
        right_buttons.grid(row=0, column=1, sticky="e")
        
        # Edit button
        edit_btn = ttk.Button(right_buttons, text="Edit Selected", 
                             command=self.edit_selected,
                             style="Secondary.TButton")
        edit_btn.grid(row=0, column=0, padx=(0, 10))
        
        # Delete button
        delete_btn = ttk.Button(right_buttons, text="Delete Selected", 
                               command=self.delete_selected,
                               style="Secondary.TButton")
        delete_btn.grid(row=0, column=1)
    
    def load_reservations(self):
        """Load all reservations into the table"""
        try:
            # Clear existing items
            for item in self.tree.get_children():
                self.tree.delete(item)
            
            # Get reservations from database
            reservations = self.app.get_all_reservations()
            
            if not reservations:
                # Show message when no reservations found
                self.tree.insert("", "end", values=("No reservations found", "", "", "", "", "", "", ""))
                return
            
            # Insert reservations into tree
            for i, reservation in enumerate(reservations):
                # Format the created date
                try:
                    created_date = datetime.fromisoformat(reservation[7]).strftime("%Y-%m-%d %H:%M")
                except:
                    created_date = reservation[7]
                
                values = (
                    reservation[0],  # ID
                    reservation[1],  # Name
                    reservation[2],  # Flight Number
                    reservation[3],  # Departure
                    reservation[4],  # Destination
                    reservation[5],  # Date
                    reservation[6],  # Seat Number
                    created_date     # Created At
                )
                
                # Alternate row colors
                tag = "evenrow" if i % 2 == 0 else "oddrow"
                self.tree.insert("", "end", values=values, tags=(tag,))
        
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load reservations: {str(e)}")
    
    def on_search(self, event):
        """Handle real-time search as user types"""
        # Optional: implement real-time search
        pass
    
    def search_reservations(self):
        """Search reservations based on search term"""
        search_term = self.search_var.get().strip()
        
        if not search_term:
            self.load_reservations()
            return
        
        try:
            # Clear existing items
            for item in self.tree.get_children():
                self.tree.delete(item)
            
            # Search in database
            reservations = self.app.db_manager.search_reservations(search_term)
            
            if not reservations:
                self.tree.insert("", "end", values=(f"No results found for '{search_term}'", "", "", "", "", "", "", ""))
                return
            
            # Insert search results
            for i, reservation in enumerate(reservations):
                try:
                    created_date = datetime.fromisoformat(reservation[7]).strftime("%Y-%m-%d %H:%M")
                except:
                    created_date = reservation[7]
                
                values = (
                    reservation[0],  # ID
                    reservation[1],  # Name
                    reservation[2],  # Flight Number
                    reservation[3],  # Departure
                    reservation[4],  # Destination
                    reservation[5],  # Date
                    reservation[6],  # Seat Number
                    created_date     # Created At
                )
                
                tag = "evenrow" if i % 2 == 0 else "oddrow"
                self.tree.insert("", "end", values=values, tags=(tag,))
        
        except Exception as e:
            messagebox.showerror("Error", f"Search failed: {str(e)}")
    
    def clear_search(self):
        """Clear search and reload all reservations"""
        self.search_var.set("")
        self.load_reservations()
    
    def get_selected_reservation_id(self):
        """Get the ID of the currently selected reservation"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select a reservation first.")
            return None
        
        item = self.tree.item(selection[0])
        reservation_id = item['values'][0]
        
        # Check if it's a valid ID (not a message row)
        try:
            return int(reservation_id)
        except (ValueError, IndexError):
            messagebox.showwarning("Invalid Selection", "Please select a valid reservation.")
            return None
    
    def on_double_click(self, event):
        """Handle double-click to edit reservation"""
        self.edit_selected()
    
    def edit_selected(self):
        """Edit the selected reservation"""
        reservation_id = self.get_selected_reservation_id()
        if reservation_id:
            self.app.show_edit_page(reservation_id)
    
    def delete_selected(self):
        """Delete the selected reservation"""
        reservation_id = self.get_selected_reservation_id()
        if reservation_id:
            self.app.delete_reservation(reservation_id)

# Test the reservations page
if __name__ == "__main__":
    class MockApp:
        def __init__(self):
            # Mock database manager
            class MockDB:
                def search_reservations(self, term):
                    return []
            
            self.db_manager = MockDB()
        
        def show_home_page(self):
            print("Navigate to home page")
        
        def show_booking_page(self):
            print("Navigate to booking page")
        
        def show_edit_page(self, reservation_id):
            print(f"Navigate to edit page for reservation {reservation_id}")
        
        def get_all_reservations(self):
            # Mock data
            return [
                (1, "John Doe", "AA123", "New York", "London", "2024-12-25", "12A", "2024-09-16 10:30:00"),
                (2, "Jane Smith", "DL456", "Los Angeles", "Tokyo", "2024-12-30", "15B", "2024-09-16 11:45:00"),
            ]
        
        def delete_reservation(self, reservation_id):
            print(f"Delete reservation {reservation_id}")
    
    root = tk.Tk()
    root.title("FlySky Reservations - View Reservations")
    root.geometry("1000x700")
    
    app = MockApp()
    reservations_page = ReservationsPage(root, app)
    
    root.mainloop()