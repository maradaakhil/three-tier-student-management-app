from flask import Flask, request, jsonify
import mysql.connector
import os
import time

app = Flask(__name__)

def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "db"),
        user=os.getenv("DB_USER", "studentuser"),
        password=os.getenv("DB_PASSWORD", "studentpass"),
        database=os.getenv("DB_NAME", "studentdb")
    )

def initialize_database():
    for attempt in range(20):
        try:
            connection = get_connection()
            cursor = connection.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    age INT NOT NULL
                )
            """)

            connection.commit()
            cursor.close()
            connection.close()
            print("Database initialized")
            return

        except mysql.connector.Error as error:
            print("Waiting for database:", error)
            time.sleep(3)

    raise RuntimeError("Could not connect to MySQL")

@app.route("/api/students", methods=["GET"])
def get_students():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return jsonify(students)

@app.route("/api/students", methods=["POST"])
def add_student():
    data = request.get_json(silent=True) or {}

    name = data.get("name")
    age = data.get("age")

    if not isinstance(name, str) or not name.strip():
        return jsonify({"error": "Valid name is required"}), 400

    if not isinstance(age, int) or isinstance(age, bool) or age < 1 or age > 120:
        return jsonify({"error": "Valid age is required"}), 400

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO students (name, age) VALUES (%s, %s)",
        (name.strip(), age)
    )

    connection.commit()

    cursor.close()
    connection.close()

    return jsonify({"message": "Student added successfully"}), 201

if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=5000)
