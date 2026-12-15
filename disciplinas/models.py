from django.db import models
from professor.models import Professor

class Disciplina(models.Model):
    nome = models.CharField(max_length=100)
    codigo = models.CharField(max_length=20)
    carga_horaria = models.IntegerField()
    professor = models.ForeignKey(Professor, on_delete=models.CASCADE, related_name='disciplinas_ministradas')

    def __str__(self):
        return self.nome