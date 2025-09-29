from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

# Database connection function
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",   # ✅ keep only localhost
        port=3306,          # ✅ specify port separately
        user="root",        # change if you have another MySQL user
        password="root",    # change to your MySQL password
        database="flask_signup"
    )

@app.route('/')
def home():
    return redirect(url_for('signup'))

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        email    = request.form['email']
        password = request.form['password']

        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO users (username, email, password) VALUES (%s, %s, %s)",
                (username, email, password)
            )
            conn.commit()
            cursor.close()
            conn.close()
            return render_template('success.html', username=username)
        except Error as e:
            return f"An error occurred: {e}"

    return render_template('signup.html')

if __name__ == '__main__':
    app.run(debug=True)
