from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from datetime import datetime, timedelta
import json
import os

app = Flask(__name__)
app.secret_key = 'doctor_booking_secret_key'

# In-memory storage (replace with a database in production)
appointments = []
appointment_id_counter = 1

DOCTORS = [
    {"id": 1, "name": "Dr. Priya Sharma", "specialty": "Cardiologist", "avatar": "❤️", "slots_per_day": 8},
    {"id": 2, "name": "Dr. Arjun Mehta", "specialty": "Neurologist", "avatar": "🧠", "slots_per_day": 6},
    {"id": 3, "name": "Dr. Sneha Rao", "specialty": "Dermatologist", "avatar": "✨", "slots_per_day": 10},
    {"id": 4, "name": "Dr. Vikram Iyer", "specialty": "Orthopedist", "avatar": "🦴", "slots_per_day": 7},
    {"id": 5, "name": "Dr. Kavya Nair", "specialty": "Pediatrician", "avatar": "👶", "slots_per_day": 9},
    {"id": 6, "name": "Dr. Rajan Patel", "specialty": "General Physician", "avatar": "🩺", "slots_per_day": 12},
]

TIME_SLOTS = [
    "09:00 AM", "09:30 AM", "10:00 AM", "10:30 AM",
    "11:00 AM", "11:30 AM", "12:00 PM", "02:00 PM",
    "02:30 PM", "03:00 PM", "03:30 PM", "04:00 PM",
    "04:30 PM", "05:00 PM"
]

def get_booked_slots(doctor_id, date):
    return [a['time'] for a in appointments if a['doctor_id'] == doctor_id and a['date'] == date]

def get_available_slots(doctor_id, date):
    booked = get_booked_slots(doctor_id, date)
    return [s for s in TIME_SLOTS if s not in booked]

@app.route('/')
def index():
    today = datetime.now().strftime('%Y-%m-%d')
    return render_template('index.html', doctors=DOCTORS, today=today)

@app.route('/book', methods=['GET', 'POST'])
def book():
    global appointment_id_counter
    if request.method == 'POST':
        doctor_id = int(request.form.get('doctor_id'))
        date = request.form.get('date')
        time = request.form.get('time')
        patient_name = request.form.get('patient_name').strip()
        patient_phone = request.form.get('patient_phone').strip()
        reason = request.form.get('reason', '').strip()

        # Validate
        if not all([doctor_id, date, time, patient_name, patient_phone]):
            flash('Please fill in all required fields.', 'error')
            return redirect(url_for('book'))

        # Check slot still available
        booked = get_booked_slots(doctor_id, date)
        if time in booked:
            flash('That slot was just booked. Please choose another.', 'error')
            return redirect(url_for('book'))

        doctor = next(d for d in DOCTORS if d['id'] == doctor_id)
        appt = {
            'id': appointment_id_counter,
            'doctor_id': doctor_id,
            'doctor_name': doctor['name'],
            'specialty': doctor['specialty'],
            'date': date,
            'time': time,
            'patient_name': patient_name,
            'patient_phone': patient_phone,
            'reason': reason,
            'booked_at': datetime.now().strftime('%Y-%m-%d %H:%M')
        }
        appointments.append(appt)
        appointment_id_counter += 1
        return redirect(url_for('confirmation', appt_id=appt['id']))

    doctor_id = request.args.get('doctor_id', type=int)
    selected_doctor = next((d for d in DOCTORS if d['id'] == doctor_id), None)
    today = datetime.now().strftime('%Y-%m-%d')
    return render_template('book.html', doctors=DOCTORS, selected_doctor=selected_doctor, today=today)

@app.route('/slots')
def slots():
    doctor_id = request.args.get('doctor_id', type=int)
    date = request.args.get('date')
    available = get_available_slots(doctor_id, date)
    booked = get_booked_slots(doctor_id, date)
    return jsonify({'available': available, 'booked': booked})

@app.route('/confirmation/<int:appt_id>')
def confirmation(appt_id):
    appt = next((a for a in appointments if a['id'] == appt_id), None)
    if not appt:
        return redirect(url_for('index'))
    return render_template('confirmation.html', appt=appt)

@app.route('/appointments')
def view_appointments():
    sorted_appts = sorted(appointments, key=lambda x: (x['date'], x['time']), reverse=True)
    return render_template('appointments.html', appointments=sorted_appts)

@app.route('/cancel/<int:appt_id>', methods=['POST'])
def cancel(appt_id):
    global appointments
    appointments = [a for a in appointments if a['id'] != appt_id]
    flash('Appointment cancelled successfully.', 'success')
    return redirect(url_for('view_appointments'))

if __name__ == '__main__':
    app.run(debug=True)
