from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField, FloatField
from wtforms.validators import DataRequired, Length

class CustomerForm(FlaskForm):
    name = StringField('اسم الزبون', validators=[DataRequired(), Length(min=2, max=100)])
    phone = StringField('رقم الهاتف', validators=[DataRequired(), Length(min=8, max=20)])
    address = StringField('العنوان')
    
    # Specific Measurement Fields
    length = FloatField('الطول', validators=[DataRequired()])
    shoulder = FloatField('الكتف', validators=[DataRequired()])
    sleeve = FloatField('الردن (الكم)', validators=[DataRequired()])
    chest = FloatField('الصدر', validators=[DataRequired()])
    waist = FloatField('الخصر')
    neck = FloatField('الياخة (الرقبة)', validators=[DataRequired()])
    
    notes = TextAreaField('ملاحظات إضافية')
    submit = SubmitField('حفظ')
