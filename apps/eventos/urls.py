from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('novo-evento/', views.novo_evento, name='novo_evento'),
    path('novo-evento/sucesso/', views.novo_evento_sucesso, name='novo_evento_sucesso'),
    path('alterar-evento/<int:codigo_evento>/', views.alterar_evento, name='alterar_evento'),
    path('alterar-evento/sucesso/', views.alterar_evento_sucesso, name='alterar_evento_sucesso'),
    path('excluir-evento/<int:codigo_evento>/', views.excluir_evento, name='excluir_evento'),
]