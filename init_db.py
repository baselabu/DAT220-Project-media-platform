import sqlite3
import os

DB_PATH = 'social_media.db'

def init_db():
    """Initialiser databasen med skjema og testdata."""
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    print("Oppretter databaseskjema...")
    
    with open('schema.sql', 'r', encoding='utf-8') as f:
        schema_script = f.read()
        cursor.executescript(schema_script)
    
    print("Legger til testdata...")
    
    with open('sample_data.sql', 'r', encoding='utf-8') as f:
        data_script = f.read()
        cursor.executescript(data_script)
    
    conn.commit()
    conn.close()
    
    print(f"Database initialisert: {DB_PATH}")
   

if __name__ == "__main__":
    init_db()
