import os
import shutil
from flask import render_template, send_from_directory, request, flash, redirect, url_for, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from app.settings import bp

@bp.route('/')
@login_required
def index():
    return render_template('settings/index.html', title='الإعدادات')

@bp.route('/backup')
@login_required
def backup_db():
    try:
        # Assumes the db is 'site.db' in the instance folder as per config
        # Safe way to get instance path
        instance_path = current_app.instance_path
        db_filename = 'site.db'
        
        return send_from_directory(directory=instance_path, path=db_filename, as_attachment=True)
    except Exception as e:
        flash(f'حدث خطأ أثناء النسخ الاحتياطي: {str(e)}', 'danger')
        return redirect(url_for('settings.index'))

@bp.route('/restore', methods=['POST'])
@login_required
def restore_db():
    if 'db_file' not in request.files:
        flash('لم يتم اختيار ملف', 'danger')
        return redirect(url_for('settings.index'))
    
    file = request.files['db_file']
    
    if file.filename == '':
        flash('لم يتم اختيار ملف', 'danger')
        return redirect(url_for('settings.index'))
    
    if file:
        try:
            filename = secure_filename(file.filename)
            instance_path = current_app.instance_path
            db_path = os.path.join(instance_path, 'site.db')
            backup_path = os.path.join(instance_path, 'site.db.bak')
            
            # Create a backup of the current DB before overwriting
            if os.path.exists(db_path):
                shutil.copy2(db_path, backup_path)
            
            # Save the new file
            file.save(db_path)
            
            flash('تم استعادة قاعدة البيانات بنجاح', 'success')
        except Exception as e:
            flash(f'حدث خطأ أثناء الاستعادة: {str(e)}', 'danger')
            
    return redirect(url_for('settings.index'))
