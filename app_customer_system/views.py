from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView
from .forms import CustomerCreationForm
from django.contrib.auth.views import LoginView
# Create your views here.
def home(request):
    return render(request, "home.html")
class SignUp(CreateView):
    form_class = CustomerCreationForm
    success_url = reverse_lazy('home')
    template_name = "accounts/signup.html"

class CustomLoginView(LoginView):
    template_name = "accounts/login.html"