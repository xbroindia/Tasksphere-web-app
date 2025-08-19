from flask_wtf import FlaskForm
from wtforms import StringField,PasswordField,EmailField,validators,SubmitField
from wtforms.validators import ValidationError
from app.models.users import Users

class Register_form(FlaskForm):
      username = StringField("Enter your username",[validators.DataRequired("Please dont leave name field empty"),validators.Length(min=3,max=50)])
      password = PasswordField("Enter Your Password",[validators.DataRequired("Please dont leave password field empty"),validators.Length(min=8,max=50)])
      email = EmailField("Enter your email address",[validators.DataRequired("Please dont leave name email empty")])
      submit = SubmitField("register")
      
      def validate_email(self,email):
          existing_email = Users.query.filter(Users.email == email.data).first()
          if existing_email:
             raise ValidationError("Email is already taken! try another one")
            
      def validate_username(self,username):
           existing_username = Users.query.filter(Users.name == username.data).first()
           if existing_username:
              raise ValidationError("username alredy taken! try another one ")