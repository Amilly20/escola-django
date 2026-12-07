from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('listar/', views.listar, name='listar_alunos'),
    path('cadastrar/', views.cadastrar, name='cadastrar_alunos'),     
    path('pesquisar/', views.pesquisar, name='pesquisar_alunos'),
    path('atualizar/<int:id>/', views.atualizar, name='atualizar_alunos'),
    path('excluir/<int:id>/', views.excluir, name='excluir_alunos'),
]