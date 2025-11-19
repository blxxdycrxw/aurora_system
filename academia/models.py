from django.db import models
from django.contrib.auth.models import User

class Curso(models.Model):
    nome = models.CharField(max_length=100)
    duracao_meses = models.IntegerField()
    turno = models.CharField(max_length=50)
    descricao = models.TextField()
    coordenador = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    ativo = models.BooleanField(default=True)
    codigo = models.CharField(max_length=10, unique=True)

    def __str__(self):  
        return self.nome
