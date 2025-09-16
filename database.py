import sqlite3
import os
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_name="flights.db"):
        self.db_name = db_name
        self.connection = None
        self.cursor = None
        self.connect()
        self.create_tables()
    
    def connect(self):
        """Establish database connection"""
        try:
            self.connection = sqlite3.connect(self.db_name)
            self.cursor = self.connection.cursor()
            # Enable foreign keys
            self.cursor.execute("PRAGMA foreign_keys = ON")
            print(f"Connected to database: {self.db_name}")
        except sqlite3.Error as e:
            print(f"Error connecting to database: {e}")
            raise
    
    def create_tables(self):
        """Create the reservations table if it doesn't exist"""
        create_table_sql = """
        CREATE TABLE IF NOT EXISTS reservations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            flight_number TEXT NOT NULL,
            departure TEXT NOT NULL,
            destination TEXT NOT NULL,
            date TEXT NOT NULL,
            seat_number TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
        
        try:
            self.cursor.execute(create_table_sql)
            self.connection.commit()
            print("Database table created/verified successfully")
        except sqlite3.Error as e:
            print(f"Error creating table: {e}")
            raise
    
    def create_reservation(self, reservation_data):
        """
        Create a new flight reservation
        Args:
            reservation_data (dict): Dictionary containing reservation details
        Returns:
            int: ID of the created reservation
        """
        insert_sql = """
        INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number)
        VALUES (?, ?, ?, ?, ?, ?)
        """
        
        try:
            values = (
                reservation_data['name'],
                reservation_data['flight_number'],
                reservation_data['departure'],
                reservation_data['destination'],
                reservation_data['date'],
                reservation_data['seat_number']
            )
            
            self.cursor.execute(insert_sql, values)
            self.connection.commit()
            reservation_id = self.cursor.lastrowid
            print(f"Reservation created with ID: {reservation_id}")
            return reservation_id
            
        except sqlite3.Error as e:
            print(f"Error creating reservation: {e}")
            self.connection.rollback()
            raise
    
    def get_all_reservations(self):
        """
        Retrieve all reservations from the database
        Returns:
            list: List of tuples containing reservation data
        """
        select_sql = """
        SELECT id, name, flight_number, departure, destination, date, seat_number, created_at
        FROM reservations
        ORDER BY created_at DESC
        """
        
        try:
            self.cursor.execute(select_sql)
            reservations = self.cursor.fetchall()
            print(f"Retrieved {len(reservations)} reservations")
            return reservations
            
        except sqlite3.Error as e:
            print(f"Error retrieving reservations: {e}")
            raise
    
    def get_reservation(self, reservation_id):
        """
        Retrieve a specific reservation by ID
        Args:
            reservation_id (int): ID of the reservation
        Returns:
            tuple: Reservation data or None if not found
        """
        select_sql = """
        SELECT id, name, flight_number, departure, destination, date, seat_number, created_at
        FROM reservations
        WHERE id = ?
        """
        
        try:
            self.cursor.execute(select_sql, (reservation_id,))
            reservation = self.cursor.fetchone()
            print(f"Retrieved reservation ID: {reservation_id}")
            return reservation
            
        except sqlite3.Error as e:
            print(f"Error retrieving reservation: {e}")
            raise
    
    def update_reservation(self, reservation_id, reservation_data):
        """
        Update an existing reservation
        Args:
            reservation_id (int): ID of the reservation to update
            reservation_data (dict): Updated reservation details
        Returns:
            bool: True if successful, False otherwise
        """
        update_sql = """
        UPDATE reservations
        SET name = ?, flight_number = ?, departure = ?, destination = ?, 
            date = ?, seat_number = ?, updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
        """
        
        try:
            values = (
                reservation_data['name'],
                reservation_data['flight_number'],
                reservation_data['departure'],
                reservation_data['destination'],
                reservation_data['date'],
                reservation_data['seat_number'],
                reservation_id
            )
            
            self.cursor.execute(update_sql, values)
            self.connection.commit()
            
            if self.cursor.rowcount > 0:
                print(f"Reservation {reservation_id} updated successfully")
                return True
            else:
                print(f"No reservation found with ID: {reservation_id}")
                return False
                
        except sqlite3.Error as e:
            print(f"Error updating reservation: {e}")
            self.connection.rollback()
            raise
    
    def delete_reservation(self, reservation_id):
        """
        Delete a reservation
        Args:
            reservation_id (int): ID of the reservation to delete
        Returns:
            bool: True if successful, False otherwise
        """
        delete_sql = "DELETE FROM reservations WHERE id = ?"
        
        try:
            self.cursor.execute(delete_sql, (reservation_id,))
            self.connection.commit()
            
            if self.cursor.rowcount > 0:
                print(f"Reservation {reservation_id} deleted successfully")
                return True
            else:
                print(f"No reservation found with ID: {reservation_id}")
                return False
                
        except sqlite3.Error as e:
            print(f"Error deleting reservation: {e}")
            self.connection.rollback()
            raise
    
    def search_reservations(self, search_term):
        """
        Search reservations by name, flight number, or destination
        Args:
            search_term (str): Term to search for
        Returns:
            list: List of matching reservations
        """
        search_sql = """
        SELECT id, name, flight_number, departure, destination, date, seat_number, created_at
        FROM reservations
        WHERE name LIKE ? OR flight_number LIKE ? OR destination LIKE ?
        ORDER BY created_at DESC
        """
        
        try:
            search_pattern = f"%{search_term}%"
            self.cursor.execute(search_sql, (search_pattern, search_pattern, search_pattern))
            reservations = self.cursor.fetchall()
            print(f"Found {len(reservations)} reservations matching '{search_term}'")
            return reservations
            
        except sqlite3.Error as e:
            print(f"Error searching reservations: {e}")
            raise
    
    def get_reservation_count(self):
        """
        Get total number of reservations
        Returns:
            int: Total count of reservations
        """
        count_sql = "SELECT COUNT(*) FROM reservations"
        
        try:
            self.cursor.execute(count_sql)
            count = self.cursor.fetchone()[0]
            return count
            
        except sqlite3.Error as e:
            print(f"Error getting reservation count: {e}")
            raise
    
    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
            print("Database connection closed")
    
    def __del__(self):
        """Destructor to ensure connection is closed"""
        self.close()

# Test the database functionality
if __name__ == "__main__":
    # Create a test instance
    db = DatabaseManager()
    
    # Test data
    test_reservation = {
        'name': 'John Doe',
        'flight_number': 'AA123',
        'departure': 'New York',
        'destination': 'London',
        'date': '2024-12-25',
        'seat_number': '12A'
    }
    
    try:
        # Test create
        reservation_id = db.create_reservation(test_reservation)
        
        # Test read
        all_reservations = db.get_all_reservations()
        print(f"Total reservations: {len(all_reservations)}")
        
        # Test update
        test_reservation['seat_number'] = '15B'
        db.update_reservation(reservation_id, test_reservation)
        
        # Test search
        results = db.search_reservations('John')
        print(f"Search results: {len(results)}")
        
        print("Database test completed successfully!")
        
    except Exception as e:
        print(f"Database test failed: {e}")
    
    finally:
        db.close()