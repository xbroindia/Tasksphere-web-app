from flask_wtf import FlaskForm
from wtforms import StringField,PasswordField,validators,SubmitField


class Login_form(FlaskForm):
      username_email= StringField("Enter Your Username/email", [validators.Length(min=3,max=50),   validators.DataRequired()])
      password = PasswordField("Enter Your Password",[validators.Length(min=8,max=20),validators.DataRequired()])
      submit = SubmitField("submit")
      