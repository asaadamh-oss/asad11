from flask import render_template
from flask_login import login_required
from app import db
from app.sales import bp
from app.models import TailoringOrder, Sale
from sqlalchemy import func

@bp.route('/')
@login_required
def index():
    # Show orders that are 'delivered' (completed sales)
    # Using 'delivered' as the proxy for a completed sale for now
    completed_orders = TailoringOrder.query.filter_by(status='delivered').order_by(TailoringOrder.actual_delivery_date.desc()).all()
    
    # Calculate total revenue
    total_revenue = db.session.query(func.sum(TailoringOrder.price)).filter_by(status='delivered').scalar() or 0
    
    return render_template('sales/index.html', title='سجل الإيرادات (المبيعات)', orders=completed_orders, total_revenue=total_revenue)

# Removed POS and Fabric routes as per request
