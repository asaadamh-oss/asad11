import sqlite3
import os

db_path = os.path.join('instance', 'site.db')
if not os.path.exists(db_path):
    print(f"Database not found at {db_path}, checking root...")
    db_path = 'site.db'

print(f"Connecting to database at: {db_path}")

try:
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Add columns if they don't exist
    try:
        cursor.execute("ALTER TABLE tailoring_order ADD COLUMN receive_date TIMESTAMP")
        print("Added receive_date")
    except Exception as e:
        print(f"receive_date error (probably exists): {e}")

    try:
        cursor.execute("ALTER TABLE tailoring_order ADD COLUMN fabric_type VARCHAR(100)")
        print("Added fabric_type")
    except Exception as e:
        print(f"fabric_type error (probably exists): {e}")
        
    try:
        cursor.execute("ALTER TABLE tailoring_order ADD COLUMN fabric_quantity FLOAT")
        print("Added fabric_quantity")
    except Exception as e:
        print(f"fabric_quantity error (probably exists): {e}")

    conn.commit()
    conn.close()
    print("Migration completed.")
except Exception as e:
    print(f"Fatal error: {e}")
