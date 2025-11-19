from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_cursos, name='lista_cursos'),
    path('novo/', views.criar_curso, name='criar_curso'),
    path('editar/<int:id>/', views.editar_curso, name='editar_curso'),
    path('excluir/<int:id>/', views.excluir_curso, name='excluir_curso'),
]