from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import User, Department

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'department', 'position', 'phone')

class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'department', 'position', 'phone', 'avatar')

class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = '__all__'