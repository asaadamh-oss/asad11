from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField, SelectField, FloatField, DateField
from wtforms.validators import DataRequired

class OrderForm(FlaskForm):
    customer_id = SelectField('الزبون', coerce=int, validators=[DataRequired()])
    order_type = StringField('نوع الخياطة', validators=[DataRequired()])
    # Dates
    receive_date = DateField('تاريخ الاستلام', format='%Y-%m-%d', validators=[DataRequired()])
    expected_delivery_date = DateField('تاريخ التسليم المتوقع', format='%Y-%m-%d', validators=[DataRequired()])
    
    # Fabric Details
    fabric_type = StringField('نوع القماش', validators=[DataRequired()])
    fabric_quantity = FloatField('كمية القماش (متر)', validators=[DataRequired()])
    
    price = FloatField('السعر الكلي', validators=[DataRequired()])
    deposit = FloatField('الواصل (مقدم)', default=0.0)
    
    status = SelectField('الحالة', choices=[
        ('in_progress', 'قيد العمل'),
        ('ready', 'جاهز'),
        ('delivered', 'تم التسليم')
    ], default='in_progress')
    
    notes = TextAreaField('ملاحظات الطلب')
    submit = SubmitField('حفظ الطلب')
