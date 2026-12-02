from django import forms 
from .models import *

class SignupForm(forms.ModelForm):

    username = forms.CharField(
        required=True,
        min_length=4,
        max_length=35,
        error_messages={
            'required': 'Username is required',
            'min_length': 'Username must contain at least 4 characters',
            'max_length': 'Username cannot exceed 35 characters'
        }
    )

    password = forms.CharField(
        required=True,
        min_length=4,
        widget=forms.PasswordInput,
        error_messages={
            'required': 'Password is required',
            'min_length': 'Password must contain at least 4 characters'
        }
    )

    class Meta:
        model = User
        fields = ['username', 'password']

class LoginForm(forms.Form):
    username = forms.CharField(
        label='Username',
        required=True,
        max_length=35,
        min_length=4,
        widget=forms.TextInput(attrs={
            'class':'text-input',
            'placeholder':'Enter the username'
        }),
        error_messages={
            'required':'Username is required'
        }
    )    

    password = forms.CharField(
        label="Password",
        required=True,
        min_length=4,
        widget=forms.PasswordInput(attrs={
            'placeholder':'Enter the password'
        }),
    )     
  


