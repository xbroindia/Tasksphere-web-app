from flask_wtf import FlaskForm
from wtforms import StringField,validators,SubmitField,TextAreaField


class Task_form(FlaskForm):
      title = StringField("Enter your Task",[validators.DataRequired("Please dont leave Task field empty"),validators.Length(min=3,max=50)])
      description = TextAreaField("Enter Your Task Description",[validators.DataRequired("Please dont leave Task Discription field empty"),validators.Length(min=5,max=150)])
      submit = SubmitField("add")
      