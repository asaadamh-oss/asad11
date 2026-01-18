from app import create_app, db
from app.models import User

app = create_app()

@app.shell_context_processor
def make_shell_context():
    return {'db': db, 'User': User, 'app': app}

if __name__ == '__main__':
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
            
    app.run(debug=True)
