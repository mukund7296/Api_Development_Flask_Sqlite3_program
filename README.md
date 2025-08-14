# Api_Development_Flask_Sqlite3_program

We’ll go through **API development** in detail, build a **clear diagram**, then create a **working Python + SQLite3 API** example.

---

## **1. What is API Development?**

API development is the **process of designing, building, and deploying** an interface that allows software systems to communicate with each other.

When you develop an API, you:

* Decide **what data or actions** other systems can access.
* Choose **how requests and responses** will be structured (e.g., JSON, XML).
* Implement **endpoints** (URLs) that perform specific actions (CRUD: Create, Read, Update, Delete).
* Make sure it’s **secure**, **scalable**, and **well-documented**.

---

## **2. API Development Process**

```
[Client]  <--Request-->  [API Endpoint]  <--Query-->  [Database]
                          |   ^
                          v   |
                     [Business Logic]
```

### **Step-by-Step**

1. **Design**

   * Plan endpoints: `/users`, `/products`, `/orders`
   * Define HTTP methods: GET, POST, PUT, DELETE
   * Choose format: JSON (most common)

2. **Implement**

   * Write the backend code (Python, Flask/Django, etc.)
   * Connect to a database (SQLite, PostgreSQL, MySQL, etc.)

3. **Test**

   * Make requests (Postman, curl)
   * Validate responses

4. **Deploy**

   * Host API on a server (AWS, Azure, etc.)

---

## **3. API Diagram (Human-friendly, Text Form)**

```
[Frontend App / Client]
        |
        v
   (HTTP Request)
        |
   [Flask API Endpoint] ---[Business Logic]--- [SQLite3 Database]
        |                                       ^
        v                                       |
   (HTTP Response)                              |
        |                                       |
   [Client Receives Data] ----------------------
```

---

## **4. Example: Python + SQLite3 API (CRUD)**

We’ll use **Flask** to create the API and SQLite3 as the database.

```python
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
```

---

### **How it works**

1. **POST** `/person` → Add new person
   Request body:

   ```json
   {"name": "Alice", "age": 30}
   ```

2. **GET** `/person` → Retrieve all people

3. **PUT** `/person/1` → Update person with ID 1

4. **DELETE** `/person/1` → Delete person with ID 1

---

## 5. how to add data from terminal

To add

```json
{"name": "Alice", "age": 30}
```

into the API we just built, you’ll be making a **POST request** to `/person` with that JSON body.

Here are a few ways you can do it:

---

## **1️⃣ Using curl (Terminal Command)**

```bash
curl -X POST http://127.0.0.1:5000/person \
     -H "Content-Type: application/json" \
     -d '{"name": "Alice", "age": 30}'
```

---

## **2️⃣ Using Postman**

1. Open Postman.
2. Set method → **POST**
   URL: `http://127.0.0.1:5000/person`
3. Go to **Body → raw** → choose **JSON** format.
4. Paste:

   ```json
   {"name": "Alice", "age": 30}
   ```
5. Click **Send**.

---

## **3️⃣ Using Python (requests library)**

```python
import requests

url = "http://127.0.0.1:5000/person"
data = {"name": "Alice", "age": 30}

response = requests.post(url, json=data)
print(response.json())
```

---

**Expected API Response:**

```json
{"message": "Person added successfully"}
```

And if you now run:

```bash
curl http://127.0.0.1:5000/person
```

You should see:

```json
[{"id": 1, "name": "Alice", "age": 30}]
```

---
<img width="853" height="610" alt="image" src="https://github.com/user-attachments/assets/455cf942-65e4-443d-9ac2-bf1bb7bd0c31" />

---


