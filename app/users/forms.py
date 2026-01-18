from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length, EqualTo, ValidationError
from app.models import User

class UserForm(FlaskForm):
    username = StringField('اسم المستخدم', validators=[DataRequired(), Length(min=2, max=20)])
    password = PasswordField('كلمة المرور', validators=[Length(min=6)])
    confirm_password = PasswordField('تأكيد كلمة المرور', validators=[EqualTo('password')])
    role = SelectField('الصلاحية', choices=[('employee', 'موظف'), ('admin', 'مدير')], validators=[DataRequired()])
    submit = SubmitField('حفظ')

    def validate_username(self, username):
        # Check uniqueness but ignore if it's the current user being edited (logic handled in route usually, 
        # but for simple add form strict check is ok. For edit we need to pass existing id)
        # Simplified: Check in route or check here if not current data.
        pass
