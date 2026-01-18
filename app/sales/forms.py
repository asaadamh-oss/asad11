from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField, FloatField, SelectField, IntegerField
from wtforms.validators import DataRequired

class FabricForm(FlaskForm):
    name = StringField('اسم القماش', validators=[DataRequired()])
    code = StringField('كود القماش')
    stock_quantity = FloatField('الكمية المتوفرة (متر)', default=0.0)
    price_per_meter = FloatField('سعر المتر', validators=[DataRequired()])
    description = TextAreaField('وصف')
    submit = SubmitField('حفظ')

class SaleForm(FlaskForm):
    # For MVP, we will do a simple single-item sale or ad-hoc.
    # A real POS needs JS. capturing that here might be complex without JS.
    # Let's do a simple Form where we select Fabric and Quantity.
    customer_id = SelectField('الزبون (اختياري)', coerce=int)
    fabric_id = SelectField('القماش', coerce=int, validators=[DataRequired()])
    quantity = FloatField('الكمية (متر)', validators=[DataRequired()])
    # price will be calculated
    payment_method = SelectField('طريقة الدفع', choices=[('cash', 'نقدي'), ('credit', 'آجل')], default='cash')
    submit = SubmitField('إتمام البيع')
