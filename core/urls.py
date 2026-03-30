from django.urls import path
from . import views

urlpatterns = [
    path('api/pontos/', views.api_listar_pontos),
    path('api/pontos/entradas/', views.api_listar_entradas),
    path('api/pontos/saidas/', views.api_listar_saidas),
]
