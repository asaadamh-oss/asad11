from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.customers import bp
from app.models import Customer
from app.customers.forms import CustomerForm

@bp.route('/', methods=['GET'])
@login_required
def index():
    page = request.args.get('page', 1, type=int)
    search_query = request.args.get('q', '')
    
    query = Customer.query
    if search_query:
        query = query.filter(Customer.name.contains(search_query) | Customer.phone.contains(search_query))
        
    customers = query.order_by(Customer.created_at.desc()).all()
    return render_template('customers/list.html', title='الزبائن', customers=customers, search_query=search_query)

import json

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    form = CustomerForm()
    if form.validate_on_submit():
        # Serialize measurements to JSON
        measurements_data = {
            'الطول': form.length.data,
            'الكتف': form.shoulder.data,
            'الردن': form.sleeve.data,
            'الصدر': form.chest.data,
            'الخصر': form.waist.data,
            'الياخة': form.neck.data
        }
        
        customer = Customer(
            name=form.name.data,
            phone=form.phone.data,
            address=form.address.data,
            notes=form.notes.data,
            measurements=json.dumps(measurements_data, ensure_ascii=False)
        )
        db.session.add(customer)
        db.session.commit()
        flash('تم إضافة الزبون بنجاح!', 'success')
        return redirect(url_for('customers.index'))
    return render_template('customers/form.html', title='إضافة زبون جديد', form=form, legend='إضافة زبون جديد')

@bp.route('/<int:customer_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(customer_id):
    customer = Customer.query.get_or_404(customer_id)
    form = CustomerForm()
    if form.validate_on_submit():
        customer.name = form.name.data
        customer.phone = form.phone.data
        customer.address = form.address.data
        customer.notes = form.notes.data
        
        measurements_data = {
            'الطول': form.length.data,
            'الكتف': form.shoulder.data,
            'الردن': form.sleeve.data,
            'الصدر': form.chest.data,
            'الخصر': form.waist.data,
            'الياخة': form.neck.data
        }
        customer.measurements = json.dumps(measurements_data, ensure_ascii=False)
        
        db.session.commit()
        flash('تم تعديل بيانات الزبون بنجاح!', 'success')
        return redirect(url_for('customers.index'))
    elif request.method == 'GET':
        form.name.data = customer.name
        form.phone.data = customer.phone
        form.address.data = customer.address
        form.notes.data = customer.notes
        
        # Try to parse existing measurements
        try:
            if customer.measurements:
                m_data = json.loads(customer.measurements)
                # Check if it's the dict structure we expect
                if isinstance(m_data, dict):
                    form.length.data = m_data.get('الطول')
                    form.shoulder.data = m_data.get('الكتف')
                    form.sleeve.data = m_data.get('الردن')
                    form.chest.data = m_data.get('الصدر')
                    form.waist.data = m_data.get('الخصر')
                    form.neck.data = m_data.get('الياخة')
        except:
            # If parsing fails (old text data), pass or handle gracefully. 
            # Fields will remain empty, user has to re-enter which is fine for migration.
            pass
            
    return render_template('customers/form.html', title='تعديل بيانات الزبون', form=form, legend='تعديل بيانات الزبون')

@bp.route('/<int:customer_id>/delete', methods=['POST'])
@login_required
def delete(customer_id):
    if current_user.role != 'admin':
        flash('ليس لديك صلاحية الحذف', 'danger')
        return redirect(url_for('customers.index'))
    
    customer = Customer.query.get_or_404(customer_id)
    db.session.delete(customer)
    db.session.commit()
    flash('تم حذف الزبون بنجاح', 'success')
    return redirect(url_for('customers.index'))

@bp.route('/get_details/<int:customer_id>')
@login_required
def get_details(customer_id):
    customer = Customer.query.get_or_404(customer_id)
    try:
        measurements = json.loads(customer.measurements) if customer.measurements else {}
    except:
        measurements = {}
        
    return {
        'id': customer.id,
        'name': customer.name,
        'measurements': measurements
    }
