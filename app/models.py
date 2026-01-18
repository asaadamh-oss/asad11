from datetime import datetime
from flask_login import UserMixin
from app import db, login_manager

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False)
    password_hash = db.Column(db.String(60), nullable=False)
    role = db.Column(db.String(10), nullable=False, default='employee') # admin, employee
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f"User('{self.username}', '{self.role}')"

class Customer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    address = db.Column(db.String(200))
    notes = db.Column(db.Text)
    # Measurements stored as JSON text for flexibility
    # e.g. {"bust": 90, "waist": 70, ...} or just a formatted string
    measurements = db.Column(db.Text) 
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    orders = db.relationship('TailoringOrder', backref='customer', lazy=True, cascade="all, delete-orphan")

    @property
    def measurements_display(self):
        if not self.measurements:
            return "لا توجد مقاسات"
        try:
            import json
            data = json.loads(self.measurements)
            if isinstance(data, dict):
                # Format: الطول: 50, الكتف: 40...
                return ", ".join([f"{k}: {v}" for k, v in data.items() if v])
            return self.measurements # Fallback if text but not JSON dict
        except:
            return self.measurements # Fallback if standard text

class TailoringOrder(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_number = db.Column(db.String(50), nullable=True) # Manual Order Number
    customer_id = db.Column(db.Integer, db.ForeignKey('customer.id'), nullable=False)
    order_type = db.Column(db.String(50), nullable=False) # Dishdasha, Suit, Dress
    status = db.Column(db.String(20), nullable=False, default='in_progress') # in_progress, ready, delivered
    price = db.Column(db.Float, nullable=False)
    deposit = db.Column(db.Float, default=0.0)
    receive_date = db.Column(db.DateTime, nullable=True) # Date taken from customer
    expected_delivery_date = db.Column(db.DateTime)
    actual_delivery_date = db.Column(db.DateTime)
    fabric_type = db.Column(db.String(100), nullable=True)
    fabric_quantity = db.Column(db.Float, nullable=True) # In meters
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

class Fabric(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    code = db.Column(db.String(50), unique=True)
    stock_quantity = db.Column(db.Float, default=0.0) # In meters
    price_per_meter = db.Column(db.Float, nullable=False)
    description = db.Column(db.Text)

class Sale(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey('customer.id'), nullable=True) # Optional for walk-in
    total_amount = db.Column(db.Float, nullable=False)
    payment_method = db.Column(db.String(20), default='cash') # cash, credit
    date = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    # Simple JSON to store items sold snapshot: [{"fabric_id": 1, "meters": 3, "price": 150}, ...]
    items_json = db.Column(db.Text)
