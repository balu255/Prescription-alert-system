from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ---------------------
# Database Model
# ---------------------

class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    phone = db.Column(db.String(15))
    issue_date = db.Column(db.DateTime, default=datetime.utcnow)
    expiry_date = db.Column(db.DateTime)

# ---------------------
# Home Page
# ---------------------

@app.route('/')
def index():
    patients = Patient.query.all()
    return render_template('index.html', patients=patients)

# ---------------------
# Add Patient
# ---------------------

@app.route('/add', methods=['GET', 'POST'])
def add_patient():
    if request.method == 'POST':
        name = request.form['name']
        phone = request.form['phone']

        issue_date = datetime.utcnow()
        expiry_date = issue_date + timedelta(days=10)

        new_patient = Patient(
            name=name,
            phone=phone,
            expiry_date=expiry_date
        )

        db.session.add(new_patient)
        db.session.commit()

        print(f"Alert: Prescription valid until {expiry_date}")

        return redirect('/')

    return render_template('add_patient.html')

# ---------------------

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)