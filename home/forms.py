from django.contrib.auth.models import User 
from django.contrib.auth.forms import UserCreationForm , UserChangeForm
from .models import CustomUser
from django import forms


class UserAddForm(UserCreationForm):
    class Meta:
        model = CustomUser 
        # fields = "__all__"
        fields = ["username","phone","email","first_name","last_name","password1","password2"]


        widgets = {
            "username":forms.TextInput(attrs={"class":"form-control", "placeholder":"Username"}),
            "phone":forms.NumberInput(attrs={"class":"form-control","placeholder":"Phone Number"}),
            "email":forms.EmailInput(attrs={"class":"form-control","placeholder":"Email"}),
            "first_name":forms.TextInput(attrs={"class":"form-control", "placeholder":"First Name"}),
            "last_name":forms.TextInput(attrs={"class":"form-control", "placeholder":"Last Name"}),
        
        }

    def __init__(self, *args, **kwargs):
        super(UserAddForm, self).__init__(*args, **kwargs)
        self.fields['password1'].widget = forms.PasswordInput(attrs={'class': 'form-control  py-3', 'placeholder': 'Password'})
        self.fields['password2'].widget = forms.PasswordInput(attrs={'class': 'form-control  py-3', 'placeholder': 'Password confirmation'})


class UserUpdateForm(UserChangeForm):
    class Meta:
        model = CustomUser 
        # fields = "__all__"
        fields = ["username","phone","email","first_name","last_name","password"]


        widgets = {
            "username":forms.TextInput(attrs={"class":"form-control", "placeholder":"Username"}),
            "phone":forms.NumberInput(attrs={"class":"form-control","placeholder":"Phone Number"}),
            "email":forms.EmailInput(attrs={"class":"form-control","placeholder":"Email"}),
            "first_name":forms.TextInput(attrs={"class":"form-control", "placeholder":"First Name"}),
            "last_name":forms.TextInput(attrs={"class":"form-control", "placeholder":"Last Name"}),
        
        }

    def __init__(self, *args, **kwargs):
        super(UserUpdateForm, self).__init__(*args, **kwargs)
        self.fields['password'].widget = forms.PasswordInput(attrs={'class': 'form-control  py-3', 'placeholder': 'Password'})
       

from django import forms
from .models import Service

class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['name', 'address', 'phone', 'email', 'type_of_vehicle']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter service center name'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter service center address', 'rows': 3}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter phone number'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter email'}),
            'type_of_vehicle': forms.Select(attrs={'class': 'form-control'}),
        }

