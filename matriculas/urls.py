from django.urls import path
from . import views

urlpatterns = [
    path('listar/', views.listar, name='listar_matriculas'),
    path('cadastrar/', views.cadastrar, name='cadastrar_matriculas'),
    path('editar/<int:id>/', views.editar, name='editar_matriculas'),
    path('excluir/<int:id>/', views.excluir, name='excluir_matriculas'),
]