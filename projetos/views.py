from django.shortcuts import get_object_or_404, render

from .models import Projeto
from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DetailView,
    DeleteView
)
from .forms import ProjetoForm
from django.urls import reverse_lazy


class ProjetoListView(ListView):
    model = Projeto
    template_name = 'projetos/index.html'
    context_object_name = 'projetos'

class ProjetoDetailView(DetailView):
    model = Projeto
    template_name = 'projetos/projeto_detail.html'
    context_object_name = 'projeto'

class ProjetoCreateView(CreateView):
    model = Projeto
    form_class = ProjetoForm
    template_name = 'projetos/projeto_form.html'
    success_url = reverse_lazy('projetos:index')

class ProjetoUpdateView(UpdateView):
    model = Projeto
    form_class = ProjetoForm
    template_name = 'projetos/projeto_form.html'
    success_url = reverse_lazy('projetos:index')

class ProjetoDeleteView(DeleteView):
    model = Projeto
    template_name = 'projetos/projeto_confirm_delete.html'
    context_object_name = 'projeto'
    success_url = reverse_lazy('projetos:index')


