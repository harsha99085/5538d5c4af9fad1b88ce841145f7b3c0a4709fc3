# MediSlot — Doctor Appointment Booking

A clean, professional Flask web app for booking doctor appointment slots.

## Features
- Browse 6 specialist doctors
- Real-time slot availability checker (AJAX)
- Book appointments with patient details
- Booking confirmation page with ID
- View & cancel all appointments
- Mobile-responsive design

## Setup & Run

```bash
# 1. Install dependencies
pip install flask

# 2. Run the app
python app.py

# 3. Open in browser
# http://127.0.0.1:5000
```

## Project Structure
```
doctor-app/
├── app.py               # Flask backend (routes, data)
├── requirements.txt
└── templates/
    ├── base.html        # Shared layout & nav
    ├── index.html       # Home / doctor listing
    ├── book.html        # Booking form with slot picker
    ├── confirmation.html # Booking success page
    └── appointments.html # All appointments list
```

## Notes
- Data is stored in-memory (resets on server restart)
- For production, replace with a proper database (SQLite/PostgreSQL)
