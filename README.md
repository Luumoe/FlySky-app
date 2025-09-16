# FlySky Reservations - Flight Booking System

A desktop flight reservation application built with Python and Tkinter for managing flight bookings. This project demonstrates GUI development, database management, and software engineering principles through a practical flight booking system.

## Project Overview

This application was developed as a comprehensive desktop solution for flight reservation management. It showcases the integration of GUI programming with database operations using Python's built-in libraries, making it an excellent example of practical software development skills.

## Features

**Core Functionality:**
- Flight booking with passenger and flight details
- View and manage all reservations in a table format
- Edit existing bookings with data validation
- Delete reservations with confirmation dialogs
- Search functionality across all reservation fields

**Technical Features:**
- Modern GUI built with Tkinter
- SQLite database for data persistence
- Input validation and error handling
- Responsive design that adapts to different screen sizes
- Real-time search and filtering capabilities

## Technology Stack

- **Language**: Python 3.8+
- **GUI Framework**: Tkinter (built-in)
- **Database**: SQLite3 (built-in)
- **Architecture**: MVC (Model-View-Controller) pattern

## Installation & Setup

### Prerequisites
- Python 3.8 or higher installed on your system
- No additional packages required (uses only standard library)

### Getting Started
1. Download or clone the project files
2. Navigate to the project directory
3. Run the setup check (recommended):
   ```bash
   python setup.py
   ```
4. Start the application:
   ```bash
   python main.py
   ```

The application will automatically create the SQLite database file on first run.

## How to Use

### Booking a Flight
1. Click "Book a Flight" from the home screen
2. Fill out the booking form with:
   - Passenger name
   - Flight number (e.g., AA123)
   - Departure and destination
   - Flight date (YYYY-MM-DD format)
   - Seat assignment
3. Click "Book Flight" to save the reservation

### Managing Reservations
- **View All**: See all bookings in an organized table
- **Search**: Filter reservations using the search bar
- **Edit**: Double-click a reservation to modify details
- **Delete**: Select and delete unwanted reservations

## Project Structure

```
flight_reservation_app/
├── main.py                 # Main application controller
├── database.py             # Database operations and SQLite management
├── home.py                 # Home page interface
├── booking.py              # Flight booking form
├── reservations.py         # Reservations list and management
├── edit_reservation.py     # Edit/delete functionality
├── setup.py               # Installation verification
├── requirements.txt       # Dependencies (none needed!)
└── flights.db            # SQLite database (auto-created)
```

## Database Design

The application uses a simple but effective database schema:

```sql
CREATE TABLE reservations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    flight_number TEXT NOT NULL,
    departure TEXT NOT NULL,
    destination TEXT NOT NULL,
    date TEXT NOT NULL,
    seat_number TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Input Validation

The system includes validation for:
- **Names**: Must be at least 2 characters
- **Flight Numbers**: Alphanumeric format only
- **Dates**: YYYY-MM-DD format, no past dates allowed
- **Seat Numbers**: Format like 12A, 15B (number + letter A-F)

## Key Learning Outcomes

This project demonstrates:
- **GUI Programming**: Creating interactive desktop applications with Tkinter
- **Database Integration**: CRUD operations with SQLite
- **Software Architecture**: Organizing code using MVC pattern
- **User Experience**: Input validation and user-friendly interfaces
- **Error Handling**: Graceful handling of user errors and system issues

## Testing

Each module can be tested independently:
```bash
python database.py     # Test database operations
python booking.py      # Test booking interface
python reservations.py # Test reservation management
```

## Troubleshooting

**Common Issues:**
- Make sure Python 3.8+ is installed
- All files should be in the same directory
- Check that you have write permissions for database creation
- Run `python setup.py` to verify your system setup

## Future Improvements

Possible enhancements for extended development:
- User authentication system
- Export reservations to PDF or CSV
- Email confirmation for bookings
- Flight status integration
- Multi-user support with user accounts
- Web-based interface using Flask/Django

## What I Learned

This project helped me understand:
- How to design and implement a complete desktop application
- Database design and management principles
- User interface design considerations
- Input validation and error handling best practices
- Code organization and modular programming

## License

This project is open source and available under the MIT License.

---

**FlySky Reservations** - A student project demonstrating desktop application development