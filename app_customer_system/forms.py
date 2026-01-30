from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomerUser

class CustomerCreationForm(UserCreationForm):
    class Meta:
        model = CustomerUser
        fields = ("username", "email", "age", "phone_number")