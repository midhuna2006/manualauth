from django import forms 
from .models import *

class SignupForm(forms.ModelForm):
    class Meta:
        model = User
        fields = '__all__'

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
  


