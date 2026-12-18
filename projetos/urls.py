from django.urls import path
from .views import (
    ProjetoListView, 
    ProjetoCreateView, 
    ProjetoDeleteView, 
    ProjetoDetailView, 
    ProjetoUpdateView
)

app_name = "projetos"

urlpatterns = [
    path("", ProjetoListView.as_view(), name="index"),
    path("<int:pk>/detail/", ProjetoDetailView.as_view(), name="detail"),
    path("create/", ProjetoCreateView.as_view(), name="create"),
    path("<int:pk>/update/", ProjetoUpdateView.as_view(), name="update"),
    path("<int:pk>/delete/", ProjetoDeleteView.as_view(), name="delete"),
    
]
