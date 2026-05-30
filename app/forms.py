from flask_wtf import FlaskForm
from wtforms import StringField,IntegerField,EmailField,PasswordField,SubmitField,BooleanField
from wtforms.validators import DataRequired,EqualTo,Length,ValidationError
from app.models import User


class RegisterForm(FlaskForm):
    username = StringField(label='Fullname',validators=[DataRequired(),Length(min=8,max=22)])
    email = EmailField(label='Email',validators=[DataRequired()])
    password = PasswordField(label='Password',validators=[DataRequired(),Length(min=8,max=50)])
    cnf_password = PasswordField(label='Confirm Password',validators=[DataRequired(),Length(min=8,max=50),EqualTo('password')])
    submit = SubmitField(label='Sign Up')
    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('This username is already taken. Please choose another one')
    def validate_email(self,email):
        email = User.query.filter_by(email=email.data).first()
        if email:
            raise ValidationError('This email is already taken. Please choose another one')


class LoginForm(FlaskForm):
    email = EmailField(label='User@gmail.com',validators=[DataRequired()])
    password = PasswordField(label='Password',validators=[DataRequired(),Length(min=8)])
    remember = BooleanField(label='Remember me')
    submit = SubmitField(label='Login')




