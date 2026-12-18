from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView
from django.urls import reverse_lazy

class SignupView(CreateView):
    model = User
    form_class = UserCreationForm
    template_name = 'contas/signup.html'
    success_url = reverse_lazy('projetos:index')