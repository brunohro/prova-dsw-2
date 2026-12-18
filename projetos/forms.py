from django import forms

from .models import Integrante, Projeto

class ProjetoForm(forms.ModelForm):
    class Meta:
        model = Projeto
        fields = ['titulo', 'resumo', 'area', 'orientador', 'coorientador', 'banner']
