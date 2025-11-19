from django.contrib import admin
from .models import Curso

@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'codigo', 'duracao_meses', 'ativo')
    search_fields = ('nome', 'codigo')
    list_filter = ('ativo',)