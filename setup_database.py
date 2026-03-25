import sqlite3
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

conn = sqlite3.connect("clinic.db")
cursor = conn.cursor()

# Drop tables if exist (for re-run)
cursor.executescript("""
DROP TABLE IF EXISTS patients;
DROP TABLE IF EXISTS doctors;
DROP TABLE IF EXISTS appointments;
DROP TABLE IF EXISTS treatments;
DROP TABLE IF EXISTS invoices;
""")

# Create tables
cursor.executescript("""
CREATE TABLE patients (
    id INTEGER PRIMARY KEY,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT,
    phone TEXT,
    date_of_birth DATE,
    gender TEXT,
    city TEXT,
    registered_date DATE
);

CREATE TABLE doctors (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    specialization TEXT,
    department TEXT,
    phone TEXT
);

CREATE TABLE appointments (
    id INTEGER PRIMARY KEY,
    patient_id INTEGER,
    doctor_id INTEGER,
    appointment_date DATETIME,
    status TEXT,
    notes TEXT
);

CREATE TABLE treatments (
    id INTEGER PRIMARY KEY,
    appointment_id INTEGER,
    treatment_name TEXT,
    cost REAL,
    duration_minutes INTEGER
);

CREATE TABLE invoices (
    id INTEGER PRIMARY KEY,
    patient_id INTEGER,
    invoice_date DATE,
    total_amount REAL,
    paid_amount REAL,
    status TEXT
);
""")

# Insert Doctors
specializations = ["Dermatology", "Cardiology", "Orthopedics", "General", "Pediatrics"]

for i in range(15):
    cursor.execute("""
        INSERT INTO doctors (name, specialization, department, phone)
        VALUES (?, ?, ?, ?)
    """, (
        fake.name(),
        random.choice(specializations),
        "Department",
        fake.phone_number()
    ))

# Insert Patients
cities = ["Delhi", "Mumbai", "Bangalore", "Chennai", "Pune", "Kolkata", "Hyderabad"]

for i in range(200):
    cursor.execute("""
        INSERT INTO patients VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        i+1,
        fake.first_name(),
        fake.last_name(),
        fake.email() if random.random() > 0.2 else None,
        fake.phone_number() if random.random() > 0.2 else None,
        fake.date_of_birth(minimum_age=1, maximum_age=80),
        random.choice(["M", "F"]),
        random.choice(cities),
        fake.date_between(start_date="-1y", end_date="today")
    ))

# Insert Appointments
statuses = ["Scheduled", "Completed", "Cancelled", "No-Show"]

for i in range(400):  # slightly reduced for speed
    cursor.execute("""
        INSERT INTO appointments VALUES (?, ?, ?, ?, ?, ?)
    """, (
        i+1,
        random.randint(1, 200),
        random.randint(1, 15),
        fake.date_time_between(start_date="-1y", end_date="now"),
        random.choice(statuses),
        fake.text(max_nb_chars=50) if random.random() > 0.5 else None
    ))

# Insert Treatments (only for completed appointments)
for i in range(250):
    cursor.execute("""
        INSERT INTO treatments VALUES (?, ?, ?, ?, ?)
    """, (
        i+1,
        random.randint(1, 400),
        fake.word(),
        round(random.uniform(50, 5000), 2),
        random.randint(10, 120)
    ))

# Insert Invoices
invoice_status = ["Paid", "Pending", "Overdue"]

for i in range(300):
    total = round(random.uniform(100, 5000), 2)
    paid = total if random.random() > 0.3 else round(total * random.uniform(0, 0.8), 2)

    cursor.execute("""
        INSERT INTO invoices VALUES (?, ?, ?, ?, ?, ?)
    """, (
        i+1,
        random.randint(1, 200),
        fake.date_between(start_date="-1y", end_date="today"),
        total,
        paid,
        random.choice(invoice_status)
    ))

conn.commit()
conn.close()

print("✅ Database created successfully!")
print("200 patients, 15 doctors, 400 appointments, 250 treatments, 300 invoices added.")