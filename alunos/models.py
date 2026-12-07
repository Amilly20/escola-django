from django.db import models

class Aluno(models.Model):
    nome = models.CharField(max_length=100)
    idade = models.IntegerField()
    email = models.EmailField()
    telefone = models.CharField(max_length=20)
    endereco = models.CharField(max_length=200)
    matricula = models.CharField(max_length=15)
    cpf = models.CharField(max_length=18)
    cnh = models.CharField(max_length=15, blank=True, null=True)
    rg = models.CharField(blank=True, null=True, max_length=18)

    def __str__(self):
        return self.nome

