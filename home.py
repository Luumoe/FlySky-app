import tkinter as tk
from tkinter import ttk

class HomePage:
    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the home page UI"""
        # Configure grid weights for responsive design
        self.parent.grid_rowconfigure(0, weight=1)
        self.parent.grid_columnconfigure(0, weight=1)
        
        # Main container frame
        main_frame = ttk.Frame(self.parent, padding="20")
        main_frame.grid(row=0, column=0, sticky="nsew")
        main_frame.grid_columnconfigure(0, weight=1)
        
        # Header section
        self.create_header(main_frame)
        
        # Navigation cards section
        self.create_navigation_cards(main_frame)
        
        # Status section
        self.create_status_section(main_frame)
    
    def create_header(self, parent):
        """Create the header section"""
        header_frame = ttk.Frame(parent)
        header_frame.grid(row=0, column=0, pady=(0, 40), sticky="ew")
        header_frame.grid_columnconfigure(0, weight=1)
        
        # App icon/logo placeholder
        icon_frame = ttk.Frame(header_frame)
        icon_frame.grid(row=0, column=0, pady=(0, 20))
        
        # Create a simple icon using text
        icon_label = ttk.Label(icon_frame, text="✈", font=("Arial", 48), foreground="#1E88E5")
        icon_label.pack()
        
        # Welcome title
        title_label = ttk.Label(header_frame, text="Welcome to FlySky Reservations", 
                               style="Title.TLabel", foreground="#1E88E5")
        title_label.grid(row=1, column=0, pady=(0, 10))
        
        # Subtitle
        subtitle_label = ttk.Label(header_frame, 
                                 text="Book your flights and manage your reservations with our simple and intuitive system.",
                                 font=("Arial", 11), foreground="#666666")
        subtitle_label.grid(row=2, column=0)
    
    def create_navigation_cards(self, parent):
        """Create navigation cards section"""
        cards_frame = ttk.Frame(parent)
        cards_frame.grid(row=1, column=0, pady=(0, 40), sticky="ew")
        cards_frame.grid_columnconfigure(0, weight=1)
        cards_frame.grid_columnconfigure(1, weight=1)
        
        # Book Flight Card
        self.create_card(cards_frame, 0, 0, 
                        title="Book a Flight",
                        description="Reserve your next flight by providing your details and flight information.",
                        button_text="Book Flight",
                        command=self.app.show_booking_page,
                        icon="✈")
        
        # View Reservations Card
        self.create_card(cards_frame, 0, 1, 
                        title="View Reservations",
                        description="Manage your existing reservations, view details, edit or cancel if needed.",
                        button_text="View Reservations",
                        command=self.app.show_reservations_page,
                        icon="📋")
    
    def create_card(self, parent, row, col, title, description, button_text, command, icon):
        """Create a navigation card"""
        # Card frame with border effect
        card_frame = ttk.LabelFrame(parent, padding="20", text="")
        card_frame.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
        card_frame.grid_columnconfigure(0, weight=1)
        
        # Icon
        icon_label = ttk.Label(card_frame, text=icon, font=("Arial", 32), foreground="#1E88E5")
        icon_label.grid(row=0, column=0, pady=(0, 15))
        
        # Title
        title_label = ttk.Label(card_frame, text=title, style="Heading.TLabel", foreground="#333333")
        title_label.grid(row=1, column=0, pady=(0, 10))
        
        # Description
        desc_label = ttk.Label(card_frame, text=description, wraplength=250, 
                              font=("Arial", 10), foreground="#666666", justify="center")
        desc_label.grid(row=2, column=0, pady=(0, 20))
        
        # Action button
        action_btn = ttk.Button(card_frame, text=button_text, style="Primary.TButton", 
                               command=command)
        action_btn.grid(row=3, column=0, sticky="ew", pady=(10, 0))
    
    def create_status_section(self, parent):
        """Create status section with reservation count"""
        status_frame = ttk.Frame(parent)
        status_frame.grid(row=2, column=0, sticky="ew")
        status_frame.grid_columnconfigure(0, weight=1)
        
        # Get reservation count
        try:
            total_reservations = self.app.db_manager.get_reservation_count()
        except:
            total_reservations = 0
        
        # Status info
        status_text = f"Total Reservations: {total_reservations}"
        status_label = ttk.Label(status_frame, text=status_text, 
                               font=("Arial", 10), foreground="#666666")
        status_label.grid(row=0, column=0, pady=20)
        
        # Footer
        footer_label = ttk.Label(status_frame, 
                               text="FlySky Reservations © 2024 - Your trusted flight booking partner",
                               font=("Arial", 9), foreground="#999999")
        footer_label.grid(row=1, column=0, pady=(10, 0))

# Test the home page
if __name__ == "__main__":
    class MockApp:
        def __init__(self):
            self.db_manager = None
        
        def show_booking_page(self):
            print("Navigate to booking page")
        
        def show_reservations_page(self):
            print("Navigate to reservations page")
    
    root = tk.Tk()
    root.title("FlySky Reservations - Home")
    root.geometry("800x600")
    
    app = MockApp()
    home_page = HomePage(root, app)
    
    root.mainloop()