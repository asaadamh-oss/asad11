from flask import render_template
from flask_login import login_required, current_user
from app.main import bp
from app import db
from app.models import User, TailoringOrder, Customer, Sale

@bp.route('/')
@bp.route('/index')
@login_required
def index():
    # Fetch real stats
    customers_count = Customer.query.count()
    pending_orders = TailoringOrder.query.filter_by(status='in_progress').count()
    completed_orders = TailoringOrder.query.filter_by(status='ready').count()
    
    # Calculate simple total sales (this is just sum of all sales usually, or daily)
    # For now, let's just get total records or sum
    # from sqlalchemy import func
    # total_sales = db.session.query(func.sum(Sale.total_amount)).scalar() or 0
    # For MVP just showing counts to avoid complex queries if tables empty
    # Calculate total revenue from completed orders
    from sqlalchemy import func
    total_revenue = db.session.query(func.sum(TailoringOrder.price)).filter_by(status='delivered').scalar() or 0
    
    # Chart Data 1: Orders by Status
    status_counts = {
        'in_progress': TailoringOrder.query.filter_by(status='in_progress').count(),
        'ready': TailoringOrder.query.filter_by(status='ready').count(),
        'delivered': TailoringOrder.query.filter_by(status='delivered').count()
    }
    
    # Chart Data 2: Sales/Revenue Trend (Last 7 days based on delivery)
    # This is a bit advanced, simplified for now: just passing static or simple grouping if we had more data.
    # We will pass empty valid structure for now or simple query.
    # Grouping by day for 'delivered' orders.
    from datetime import timedelta, datetime
    
    dates = []
    revenues = []
    today = datetime.utcnow().date()
    for i in range(6, -1, -1):
        d = today - timedelta(days=i)
        dates.append(d.strftime('%Y-%m-%d'))
        # Sum price of orders delivered on this day
        # Note: actual_delivery_date is datetime, we need cast to date or range check
        day_revenue = db.session.query(func.sum(TailoringOrder.price))\
            .filter(func.date(TailoringOrder.actual_delivery_date) == d)\
            .scalar() or 0
        revenues.append(int(day_revenue))
    
    chart_data = {
        'status_labels': ['قيد العمل', 'جاهز', 'تم التسليم'],
        'status_values': [status_counts['in_progress'], status_counts['ready'], status_counts['delivered']],
        'sales_labels': dates,
        'sales_values': revenues
    }
    
    return render_template('dashboard/index.html', title='لوحة التحكم',
                           customers_count=customers_count,
                           pending_orders=pending_orders,
                           completed_orders=completed_orders,
                           sales_count=int(total_revenue),
                           chart_data=chart_data)
