from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Connect to the database
import os

DATABASE = os.environ.get("DATABASE_PATH", "students.db")

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

# Create database table
def create_table():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fullname TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            subject TEXT NOT NULL,
            level TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Home page
@app.route('/')
def home():
    conn = get_db_connection()
    students = conn.execute('SELECT * FROM students').fetchall()
    conn.close()
    return render_template('index.html', students=students)

# Student registration
@app.route('/register', methods=['POST'])
def register():
    fullname = request.form['fullname']
    email = request.form['email']
    phone = request.form['phone']
    subject = request.form['subject']
    level = request.form['level']

    conn = get_db_connection()
    conn.execute(
        'INSERT INTO students (fullname, email, phone, subject, level) VALUES (?, ?, ?, ?, ?)',
        (fullname, email, phone, subject, level)
    )
    conn.commit()
    conn.close()

    return '''
        <h2>Registration Successful!</h2>
        <a href="/">Register another student</a>
    '''

if __name__ == '__main__':
    create_table()
    app.run(host='0.0.0.0', port=5000, debug=False)
