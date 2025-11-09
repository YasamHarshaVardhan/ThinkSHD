from django import forms
from .models import *  # Make sure this model is correctly defined in models.py

class UserForm(forms.ModelForm):
    class Meta:
        model = Cuser
        fields = ['username', 'user_type', 'email', 'address', 'password']
        widgets = {
            'username': forms.TextInput(attrs={'placeholder': 'Enter your username'}),
            'user_type': forms.Select(attrs={'placeholder': 'Select user type'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Enter your email'}),
            'address': forms.Textarea(attrs={'placeholder': 'Enter your address', 'rows': 3}),
            'password': forms.PasswordInput(attrs={'placeholder': 'Enter your password'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            field.required = True
            field.label = ''
            field.widget.attrs['required'] = True

class LoginForm(forms.Form):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'placeholder': 'Enter your username',
            'required': True
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Enter your password',
            'required': True
        })
    )

class IdeaForm(forms.ModelForm):
    class Meta:
        model = Idea
        exclude = ['uname']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Enter idea name', 'required': True}),
            'domain': forms.TextInput(attrs={'placeholder': 'Enter domain', 'required': True}),
            'budget': forms.NumberInput(attrs={'placeholder': 'Enter budget', 'required': True}),
            'overview': forms.Textarea(attrs={'placeholder': 'Enter overview', 'rows': 2, 'required': True}),
            'description': forms.Textarea(attrs={'placeholder': 'Enter full description', 'rows': 4, 'required': True}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.label = ''
            field.required = True
            field.widget.attrs['required'] = True
