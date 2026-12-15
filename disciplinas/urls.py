from django.urls import path
from . import views

urlpatterns = [
    path('listar/', views.listar, name='listar_disciplinas'),
    path('cadastrar/', views.cadastrar, name='cadastrar_disciplinas'),
    path('editar/<int:id>/', views.editar, name='editar_disciplinas'),
    path('excluir/<int:id>/', views.excluir, name='excluir_disciplinas'),
]