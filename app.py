from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Database connection
def get_db_connection():
    conn = sqlite3.connect('employees.db')
    conn.row_factory = sqlite3.Row
    return conn

# Create table
conn = get_db_connection()
conn.execute('''
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    phone TEXT NOT NULL,
    department TEXT NOT NULL,
    salary INTEGER NOT NULL
)
''')
conn.commit()
conn.close()

# READ - Home Page
@app.route('/')
def index():
    conn = get_db_connection()
    employees = conn.execute('SELECT * FROM employees').fetchall()
    conn.close()
    return render_template('index.html', employees=employees)

# CREATE
@app.route('/add', methods=('GET', 'POST'))
def add_employee():
    if request.method == 'POST':
        id = request.form['id']
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        department = request.form['department']
        salary = request.form['salary']

        # Validation
        if not id or not name or not email:
            return "All fields are required"

        conn = get_db_connection()
        conn.execute(
            'INSERT INTO employees (id, name, email, phone, department, salary) VALUES (?, ?, ?, ?, ?, ?)',
            (id, name, email, phone, department, salary)
        )
        conn.commit()
        conn.close()
        return redirect('/')

    return render_template('add_employee.html')

# UPDATE
@app.route('/edit/<int:id>', methods=('GET', 'POST'))
def edit_employee(id):
    conn = get_db_connection()
    employee = conn.execute('SELECT * FROM employees WHERE id = ?', (id,)).fetchone()

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        department = request.form['department']
        salary = request.form['salary']

        conn.execute(
            'UPDATE employees SET name=?, email=?, phone=?, department=?, salary=? WHERE id=?',
            (name, email, phone, department, salary, id)
        )
        conn.commit()
        conn.close()
        return redirect('/')

    conn.close()
    return render_template('edit_employee.html', employee=employee)

# DELETE
@app.route('/delete/<int:id>')
def delete_employee(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM employees WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
