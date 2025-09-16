import sys
import os
import sqlite3
import tkinter as tk
from tkinter import messagebox

def check_python_version():
    """Check if Python version is compatible"""
    required_version = (3, 8)
    current_version = sys.version_info[:2]
    
    if current_version < required_version:
        print(f"❌ Python {required_version[0]}.{required_version[1]}+ required.")
        print(f"   Current version: {current_version[0]}.{current_version[1]}")
        return False
    
    print(f"✅ Python {current_version[0]}.{current_version[1]} - Compatible")
    return True

def check_tkinter():
    """Check if Tkinter is available"""
    try:
        import tkinter as tk
        # Test basic window creation
        root = tk.Tk()
        root.withdraw()  # Hide the window
        root.destroy()
        print("✅ Tkinter - Available")
        return True
    except ImportError:
        print("❌ Tkinter not available. Please install tkinter.")
        print("   On Ubuntu/Debian: sudo apt-get install python3-tk")
        print("   On macOS: Tkinter should be included with Python")
        print("   On Windows: Reinstall Python with tcl/tk option")
        return False
    except Exception as e:
        print(f"⚠️  Tkinter test failed: {e}")
        return False

def check_sqlite():
    """Check if SQLite is available"""
    try:
        import sqlite3
        # Test database creation
        test_db = ":memory:"
        conn = sqlite3.connect(test_db)
        conn.execute("CREATE TABLE test (id INTEGER)")
        conn.close()
        print("✅ SQLite3 - Available")
        return True
    except ImportError:
        print("❌ SQLite3 not available")
        return False
    except Exception as e:
        print(f"⚠️  SQLite3 test failed: {e}")
        return False

def check_files():
    """Check if all required files exist"""
    required_files = [
        'main.py',
        'database.py',
        'home.py',
        'booking.py',
        'reservations.py',
        'edit_reservation.py'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
        else:
            print(f"✅ {file} - Found")
    
    if missing_files:
        print(f"❌ Missing files: {', '.join(missing_files)}")
        return False
    
    return True

def create_database():
    """Initialize the database"""
    try:
        from database import DatabaseManager
        db = DatabaseManager()
        print("✅ Database initialized successfully")
        db.close()
        return True
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
        return False

def run_tests():
    """Run basic functionality tests"""
    print("\n🧪 Running functionality tests...")
    
    try:
        # Test database operations
        from database import DatabaseManager
        db = DatabaseManager()
        
        # Test create
        test_data = {
            'name': 'Test User',
            'flight_number': 'TEST123',
            'departure': 'Test City A',
            'destination': 'Test City B',
            'date': '2025-01-01',
            'seat_number': '1A'
        }
        
        reservation_id = db.create_reservation(test_data)
        print(f"✅ Create reservation - Success (ID: {reservation_id})")
        
        # Test read
        reservations = db.get_all_reservations()
        print(f"✅ Read reservations - Success ({len(reservations)} found)")
        
        # Test update
        test_data['seat_number'] = '2B'
        db.update_reservation(reservation_id, test_data)
        print("✅ Update reservation - Success")
        
        # Test delete
        db.delete_reservation(reservation_id)
        print("✅ Delete reservation - Success")
        
        db.close()
        return True
        
    except Exception as e:
        print(f"❌ Functionality test failed: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 FlySky Reservations Setup")
    print("=" * 40)
    
    # Check system requirements
    print("\n📋 Checking system requirements...")
    checks_passed = 0
    total_checks = 4
    
    if check_python_version():
        checks_passed += 1
    
    if check_tkinter():
        checks_passed += 1
    
    if check_sqlite():
        checks_passed += 1
    
    if check_files():
        checks_passed += 1
    
    if checks_passed != total_checks:
        print(f"\n❌ Setup failed: {checks_passed}/{total_checks} checks passed")
        print("Please resolve the issues above before running the application.")
        return False
    
    print(f"\n✅ All system checks passed ({checks_passed}/{total_checks})")
    
    # Initialize database
    print("\n📚 Initializing database...")
    if not create_database():
        print("❌ Database setup failed")
        return False
    
    # Run tests
    if run_tests():
        print("✅ All functionality tests passed")
    else:
        print("⚠️  Some functionality tests failed, but basic setup is complete")
    
    # Success message
    print("\n" + "=" * 40)
    print("🎉 Setup completed successfully!")
    print("\n📖 Quick start:")
    print("   python main.py")
    print("\n📚 For more information, see README.md")
    
    # Ask if user wants to start the application
    try:
        start_app = input("\n❓ Would you like to start the application now? (y/n): ").lower().strip()
        if start_app in ['y', 'yes']:
            print("\n🚀 Starting FlySky Reservations...")
            import main
            app = main.FlightReservationApp()
            app.run()
    except KeyboardInterrupt:
        print("\n👋 Setup completed. Run 'python main.py' to start the application.")
    
    return True

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n👋 Setup interrupted by user")
    except Exception as e:
        print(f"\n❌ Setup failed with error: {e}")
        print("Please check the error message and try again.")
        sys.exit(1)