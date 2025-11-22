from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///appointments.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Appointment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    service_type = db.Column(db.String(50), nullable=False)
    date = db.Column(db.Date, nullable=False)
    time = db.Column(db.Time, nullable=False)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Appointment {self.name} - {self.service_type}>'

# Create tables
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/appointments')
def view_appointments():
    appointments = Appointment.query.order_by(Appointment.date, Appointment.time).all()
    return render_template('appointments.html', appointments=appointments)

@app.route('/', methods=['POST'])
def book_appointment():
    try:
        name = request.form['name']
        phone = request.form['phone']
        email = request.form['email']
        service_type = request.form['service_type']
        date = datetime.strptime(request.form['date'], '%Y-%m-%d').date()
        time = datetime.strptime(request.form['time'], '%H:%M').time()
        notes = request.form.get('notes', '')

        appointment = Appointment(
            name=name,
            phone=phone,
            email=email,
            service_type=service_type,
            date=date,
            time=time,
            notes=notes
        )

        db.session.add(appointment)
        db.session.commit()
        
        return redirect(url_for('view_appointments'))
    except Exception as e:
        db.session.rollback()
        flash('An error occurred while booking the appointment. Please try again.', 'error')
        return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5002)