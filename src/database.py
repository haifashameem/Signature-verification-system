import sqlite3
import json

DB_PATH = "biometrics.db"

def init_db():
    """Initializes the SQLite database and creates the users table if it doesn't exist."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT NOT NULL,
            embedding TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def store_user_embedding(user_id, username, embedding_tensor):
    """
    Converts a PyTorch embedding tensor to a JSON string and saves it under the username.
    """
    embedding_list = embedding_tensor.squeeze().tolist()
    embedding_string = json.dumps(embedding_list)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT OR REPLACE INTO users (user_id, username, embedding) VALUES (?,?, ?)", 
            (str(user_id).strip(), username.strip().lower(), embedding_string)
        )
        conn.commit()
        return True, "User registered successfully!"
    except Exception as e:
        return False, f"Database error: {e}"
    finally:
        conn.close()

def fetch_user_embedding(user_id):
    """
    Retrieves the string embedding for a user and converts it back to a list of floats.
    Returns None if user is not found.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT embedding FROM users WHERE user_id = ?", (str(user_id).strip(),))
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return json.loads(row[0])  # Convert JSON string back to list
    return None