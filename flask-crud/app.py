from flask import Flask, request, jsonify
from db import get_db_connection

app = Flask(__name__)

# GET ALL USERS
@app.route('/users', methods=["GET"])
def get_users():
    conn = get_db_connection()
    cur = conn.cursor()
    
    cur.execute("SELECT id, name, email, age FROM users")
    rows = cur.fetchall()
    
    cur.close()
    conn.close()
    
    # Convert tuple rows into a list of dictionaries
    users = []
    for row in rows:
        users.append({
            "id": row[0],
            "name": row[1],
            "email": row[2],
            "age": row[3]
        })
        
    return jsonify(users), 200


# GET ONE USER
@app.route('/users/<int:user_id>', methods=["GET"])
def get_user(user_id):
    conn = get_db_connection()
    cur = conn.cursor()
    
    cur.execute("SELECT id, name, email, age FROM users WHERE id = %s", (user_id,))
    row = cur.fetchone()
    
    cur.close()
    conn.close()
    
    if row is None:
        return jsonify({"error": "User not found"}), 404
        
    user = {
        "id": row[0],
        "name": row[1],
        "email": row[2],
        "age": row[3]
    }
    return jsonify(user), 200


# CREATE (POST)
@app.route('/users', methods=["POST"])
def create_user():
    data = request.get_json()
    conn = get_db_connection()
    cur = conn.cursor()
    
    cur.execute(
        "INSERT INTO users (name, email, age) VALUES (%s, %s, %s)",
        (data["name"], data["email"], data.get("age")),
    )
    
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"message": "User created successfully"}), 201


# FULL UPDATE (PUT)
@app.route('/users/<int:user_id>', methods=["PUT"])
def update_user(user_id):
    data = request.get_json()
    conn = get_db_connection()
    cur = conn.cursor()
    
    cur.execute(
        "UPDATE users SET name = %s, email = %s, age = %s WHERE id = %s",
        (data["name"], data["email"], data.get("age"), user_id),
    )
    
    conn.commit()
    rows_affected = cur.rowcount
    cur.close()
    conn.close()
    
    if rows_affected == 0:
        return jsonify({"error": "User not found"}), 404
    return jsonify({"message": "User updated successfully"}), 200


# PARTIAL UPDATE (PATCH)
@app.route('/users/<int:user_id>', methods=["PATCH"])
def patch_user(user_id):
    data = request.get_json()
    
    fields = []
    values = []
    for key in ["name", "email", "age"]:
        if key in data:
            fields.append(f"{key} = %s")
            values.append(data[key])
            
    if not fields:
        return jsonify({"error": "No valid fields provided for update"}), 400
        
    values.append(user_id)
    query = f"UPDATE users SET {', '.join(fields)} WHERE id = %s"
    
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(query, tuple(values))
    
    conn.commit()
    rows_affected = cur.rowcount
    cur.close()
    conn.close()
    
    if rows_affected == 0:
        return jsonify({"error": "User not found"}), 404
    return jsonify({"message": "User partially updated successfully"}), 200


# DELETE
@app.route('/users/<int:user_id>', methods=["DELETE"])
def delete_user(user_id):
    conn = get_db_connection()
    cur = conn.cursor()
    
    cur.execute("DELETE FROM users WHERE id = %s", (user_id,))
    
    conn.commit()
    rows_affected = cur.rowcount
    cur.close()
    conn.close()
    
    if rows_affected == 0:
        return jsonify({"error": "User not found"}), 404
    return jsonify({"message": "User deleted successfully"}), 200


if __name__ == '__main__':
    app.run(debug=True)
