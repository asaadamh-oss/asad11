from flask import render_template, redirect, url_for, flash, request, abort
from flask_login import login_required, current_user
from app import db, bcrypt
from app.users import bp
from app.models import User
from app.users.forms import UserForm

@bp.route('/')
@login_required
def index():
    if current_user.role != 'admin':
        abort(403)
    users = User.query.all()
    return render_template('users/list.html', title='المستخدمين', users=users)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    if current_user.role != 'admin':
        abort(403)
        
    form = UserForm()
    if form.validate_on_submit():
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        user = User(username=form.username.data, password_hash=hashed_password, role=form.role.data)
        db.session.add(user)
        try:
            db.session.commit()
            flash('تم إضافة المستخدم بنجاح', 'success')
            return redirect(url_for('users.index'))
        except:
            db.session.rollback()
            flash('خطأ: اسم المستخدم موجود مسبقاً', 'danger')
            
    return render_template('users/form.html', title='إضافة مستخدم', form=form, legend='إضافة مستخدم جديد')

@bp.route('/<int:user_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(user_id):
    if current_user.role != 'admin':
        abort(403)
        
    user = User.query.get_or_404(user_id)
    form = UserForm()
    
    if form.validate_on_submit():
        user.username = form.username.data
        user.role = form.role.data
        if form.password.data:
            user.password_hash = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
            
        try:
            db.session.commit()
            flash('تم تحديث بيانات المستخدم', 'success')
            return redirect(url_for('users.index'))
        except:
            db.session.rollback()
            flash('حدث خطأ أثناء التحديث', 'danger')
            
    elif request.method == 'GET':
        form.username.data = user.username
        form.role.data = user.role
        
    return render_template('users/form.html', title='تعديل المستخدم', form=form, legend='تعديل بيانات المستخدم')

@bp.route('/<int:user_id>/delete', methods=['POST'])
@login_required
def delete(user_id):
    if current_user.role != 'admin':
        abort(403)
        
    user = User.query.get_or_404(user_id)
    if user.id == current_user.id:
        flash('لا يمكنك حذف حسابك الحالي!', 'danger')
        return redirect(url_for('users.index'))
        
    db.session.delete(user)
    db.session.commit()
    flash('تم حذف المستخدم', 'success')
    return redirect(url_for('users.index'))
