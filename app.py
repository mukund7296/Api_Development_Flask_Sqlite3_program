from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# --- Database Setup ---
def init_db():
    conn = sqlite3.connect('people.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS person (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT,
                        age INTEGER
                      )''')
    conn.commit()
    conn.close()

init_db()

# --- Routes ---

# Create
@app.route('/person', methods=['POST'])
def add_person():
    data = request.get_json()
    name, age = data['name'], data['age']
    conn = sqlite3.connect('people.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO person (name, age) VALUES (?, ?)", (name, age))
    conn.commit()
    conn.close()
    return jsonify({"message": "Person added successfully"}), 201

# Read
@app.route('/person', methods=['GET'])
def get_people():
    conn = sqlite3.connect('people.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM person")
    rows = cursor.fetchall()
    conn.close()
    people = [{"id": r[0], "name": r[1], "age": r[2]} for r in rows]
    return jsonify(people)

# Update
@app.route('/person/<int:pid>', methods=['PUT'])
def update_person(pid):
    data = request.get_json()
    name, age = data['name'], data['age']
    conn = sqlite3.connect('people.db')
    cursor = conn.cursor()
    cursor.execute("UPDATE person SET name=?, age=? WHERE id=?", (name, age, pid))
    conn.commit()
    conn.close()
    return jsonify({"message": "Person updated successfully"})

# Delete
@app.route('/person/<int:pid>', methods=['DELETE'])
def delete_person(pid):
    conn = sqlite3.connect('people.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM person WHERE id=?", (pid,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Person deleted successfully"})

if __name__ == '__main__':
    app.run(debug=True)
