from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = 'super_secret_key'

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    # Mock data for dashboard
    vitals = [
        {'name': 'Heart Rate', 'value': '72 bpm', 'icon': 'fa-heart-pulse', 'color': 'text-red-500'},
        {'name': 'Blood Pressure', 'value': '120/80', 'icon': 'fa-droplet', 'color': 'text-red-600'},
        {'name': 'Weight', 'value': '70 kg', 'icon': 'fa-weight-scale', 'color': 'text-blue-500'},
        {'name': 'Sleep', 'value': '7h 30m', 'icon': 'fa-bed', 'color': 'text-purple-500'},
    ]
    appointments = [
        {'doctor': 'Dr. Smith', 'specialty': 'Cardiology', 'date': '2024-05-20', 'time': '10:00 AM'},
        {'doctor': 'Dr. Jones', 'specialty': 'Dermatology', 'date': '2024-06-15', 'time': '02:30 PM'},
    ]
    return render_template('dashboard.html', vitals=vitals, appointments=appointments)

@app.route('/appointment', methods=['GET', 'POST'])
def appointment():
    if request.method == 'POST':
        flash('Appointment request sent successfully!', 'success')
        return redirect(url_for('appointment'))
    return render_template('appointment.html')

@app.route('/services')
def services():
     return render_template('services.html') # Placeholder if needed, or just keep it in index

if __name__ == '__main__':
    app.run(debug=True)
