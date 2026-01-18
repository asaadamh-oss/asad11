import sys
import os

# Debugging: Print current directory and contents
print(f"Current working directory: {os.getcwd()}")
try:
    print(f"Directory contents: {os.listdir(os.getcwd())}")
except Exception as e:
    print(f"Error listing directory: {e}")

# Add the current directory to the BEGINNING of Python path
sys.path.insert(0, os.getcwd())

from app import create_app, db
from app.models import User

app = create_app()

def init_db():
    with app.app_context():
        db.create_all()
        # Create default admin if not exists
        if not User.query.filter_by(username='admin').first():
            from flask_bcrypt import Bcrypt
            bcrypt = Bcrypt()
            hashed_password = bcrypt.generate_password_hash('admin').decode('utf-8')
            admin = User(username='admin', password_hash=hashed_password, role='admin')
            db.session.add(admin)
            db.session.commit()
            print("Admin user created: admin / admin")
        else:
            print("Admin user already exists.")

if __name__ == '__main__':
    init_db()
