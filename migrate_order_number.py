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
        cursor.execute("ALTER TABLE tailoring_order ADD COLUMN order_number VARCHAR(50)")
        print("Added order_number")
    except Exception as e:
        print(f"order_number error (probably exists): {e}")

    conn.commit()
    conn.close()
    print("Migration completed.")
except Exception as e:
    print(f"Fatal error: {e}")
