from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required
from app import db
from app.orders import bp
from app.models import TailoringOrder, Customer
from app.orders.forms import OrderForm
from datetime import datetime

from sqlalchemy import case

@bp.route('/')
@login_required
def index():
    search_query = request.args.get('q', '')
    query = TailoringOrder.query
    
    if search_query:
        query = query.filter(TailoringOrder.order_number.contains(search_query))
        
    orders = query.order_by(TailoringOrder.created_at.desc()).all()
    
    # Group by status
    grouped_orders = {
        'in_progress': [],
        'ready': [],
        'delivered': []
    }
    
    for order in orders:
        if order.status in grouped_orders:
            grouped_orders[order.status].append(order)
            
    # Prepare ordered list for template
    orders_groups = [
        ('قيد التنفيذ', grouped_orders['in_progress'], 'in_progress'),
        ('جاهز', grouped_orders['ready'], 'ready'),
        ('تم التسليم', grouped_orders['delivered'], 'delivered')
    ]
    
    return render_template('orders/list.html', title='طلبات الخياطة', orders_groups=orders_groups, search_query=search_query)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    form = OrderForm()
    # Populate customer choices
    form.customer_id.choices = [(c.id, c.name) for c in Customer.query.all()]
    if not form.customer_id.choices:
        flash('يجب إضافة زبائن أولاً!', 'warning')
        return redirect(url_for('customers.add'))
        
    if form.validate_on_submit():
        # Generate Order Number
        last_order = TailoringOrder.query.order_by(TailoringOrder.id.desc()).first()
        new_number = 1
        if last_order and last_order.order_number and last_order.order_number.isdigit():
             new_number = int(last_order.order_number) + 1
        elif last_order:
             # Fallback if mixed data, use id + 1 or just loop to find next
             new_number = last_order.id + 1

        order = TailoringOrder(
            order_number=str(new_number),
            customer_id=form.customer_id.data,
            order_type=form.order_type.data,
            price=form.price.data,
            deposit=form.deposit.data,
            receive_date=form.receive_date.data,
            expected_delivery_date=form.expected_delivery_date.data,
            fabric_type=form.fabric_type.data,
            fabric_quantity=form.fabric_quantity.data,
            status=form.status.data,
            notes=form.notes.data
        )
        db.session.add(order)
        db.session.commit()
        flash(f'تم إنشاء الطلب بنجاح (رقم الطلب: {new_number})', 'success')
        return redirect(url_for('orders.index'))
        
    return render_template('orders/form.html', title='طلب جديد', form=form, legend='إنشاء طلب جديد')

@bp.route('/<int:order_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(order_id):
    order = TailoringOrder.query.get_or_404(order_id)
    form = OrderForm()
    form.customer_id.choices = [(c.id, c.name) for c in Customer.query.all()]
    
    
    if form.validate_on_submit():
        # Don't update order_number manually
        order.customer_id = form.customer_id.data
        order.order_type = form.order_type.data
        order.price = form.price.data
        order.deposit = form.deposit.data
        order.receive_date = form.receive_date.data
        order.expected_delivery_date = form.expected_delivery_date.data
        order.fabric_type = form.fabric_type.data
        order.fabric_quantity = form.fabric_quantity.data
        order.status = form.status.data
        order.notes = form.notes.data
        
        if order.status == 'delivered' and not order.actual_delivery_date:
            order.actual_delivery_date = datetime.utcnow()
            
        db.session.commit()
        flash('تم تحديث الطلب', 'success')
        return redirect(url_for('orders.index'))
        
    elif request.method == 'GET':
        # form.order_number.data = order.order_number # Not in form anymore
        form.customer_id.data = order.customer_id
        form.order_type.data = order.order_type
        form.price.data = order.price
        form.deposit.data = order.deposit
        form.receive_date.data = order.receive_date
        form.expected_delivery_date.data = order.expected_delivery_date
        form.fabric_type.data = order.fabric_type
        form.fabric_quantity.data = order.fabric_quantity
        form.status.data = order.status
        form.notes.data = order.notes

    return render_template('orders/form.html', title='تعديل الطلب', form=form, legend='تعديل الطلب')

@bp.route('/<int:order_id>/delete', methods=['POST'])
@login_required
def delete(order_id):
    order = TailoringOrder.query.get_or_404(order_id)
    db.session.delete(order)
    db.session.commit()
    flash('تم حذف الطلب', 'success')
    return redirect(url_for('orders.index'))
