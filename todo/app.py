from flask import Flask, render_template, redirect, request, url_for
import sqlite3
from datetime import datetime, date

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('todolist.db')
    conn.row_factory = sqlite3.Row 
    return conn

conn = get_db()
conn.execute('''
    CREATE TABLE IF NOT EXISTS todoo(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task_description TEXT NOT NULL,
        created_at DATE DEFAULT CURRENT_DATE,
        due_date DATE
    )
''')
conn.commit()
conn.close()

@app.route('/')
def index():
    conn = get_db()
    data = conn.execute('SELECT * FROM todoo').fetchall()
    conn.close()
    return render_template("index.html", datas=data,today=date.today())

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        task_description = request.form['description']
        due_date = request.form['date']
        conn = get_db()
        conn.execute('INSERT INTO todoo (task_description, due_date) VALUES (?, ?)', (task_description, due_date))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/home')
def home():
    return redirect(url_for('index'))

@app.route("/today")
def today():
    conn=get_db()
    today_tasks = conn.execute("SELECT * FROM todoo WHERE due_date = DATE('now')").fetchall()
    return render_template("today.html",today=today_tasks)

@app.route("/upcoming")
def upcoming():
    conn=get_db()
    upcoming_tasks = conn.execute("SELECT * FROM todoo WHERE due_date > DATE('now')").fetchall()
    return render_template("upcoming.html",upcoming=upcoming_tasks)

    
if __name__ == '__main__':
    app.run(debug=True)

