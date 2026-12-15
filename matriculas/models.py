from django.db import models
from alunos.models import Aluno
from disciplinas.models import Disciplina

class Matricula(models.Model):
    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE, related_name='matriculas_aluno')
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE, related_name='matriculas_disciplina')
    data_matricula = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=20, default='Ativa')

    def __str__(self):
        return f"{self.aluno.nome} - {self.disciplina.nome}"