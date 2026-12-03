from django.urls import path
from . import views


urlpatterns = [
    path('',views.index, name='index'),
    path('novoUsuario/',views.novo_usuario, name='novo_usuario'),
    path('novoUsuariosucesso/',views.novo_usuario_sucesso, name='novo_usuario_sucesso'),
]
