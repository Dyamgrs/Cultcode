from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, FloatField, FileField, FieldList, SubmitField
from wtforms.validators import DataRequired

class PlaceForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired()])
    location = StringField('Location', validators=[DataRequired()])
    description = StringField('Description', validators=[DataRequired()])
    work_hours = TextAreaField('Work Hours')
    address = StringField('Address', validators=[DataRequired()])
    website = StringField('Website')
    price = TextAreaField('Price')
    photos = FieldList(FileField('Images', validators=[DataRequired()]), min_entries=1)  # Используем FieldList
    submit = SubmitField('Add Location')
