from django.test import TestCase
from django.urls import reverse

from .models import Aluno


class CadastroAlunoTests(TestCase):
    def test_formulario_envia_e_cadastra_aluno(self):
        response = self.client.get(reverse('cadastrar_alunos'))
        content = response.content.decode()
        self.assertRegex(
            content,
            r'<form method="POST">[\s\S]*name="nome"[\s\S]*name="cpf"'
            r'[\s\S]*<button type="submit">Cadastrar</button>[\s\S]*</form>',
        )

        response = self.client.post(
            reverse('cadastrar_alunos'),
            {
                'nome': 'Ana Silva',
                'idade': 16,
                'email': 'ana@example.com',
                'telefone': '11999999999',
                'endereco': 'Rua das Flores',
                'matricula': 'A123',
                'cpf': '12345678901',
                'cnh': '12345678900',
                'rg': '123456789',
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(Aluno.objects.filter(nome='Ana Silva').exists())
        self.assertContains(response, 'Aluno cadastrado com sucesso!')

    def test_navegacao_exibe_links_em_todas_as_paginas(self):
        page_routes = (
            'cadastrar_alunos',
            'listar_alunos',
            'cadastrar_professor',
            'listar_professores',
            'cadastrar_livro',
            'listar_livros',
        )
        registration_routes = (
            'cadastrar_alunos',
            'cadastrar_professor',
            'cadastrar_livro',
        )

        for page_route in page_routes:
            response = self.client.get(reverse(page_route))
            self.assertEqual(response.status_code, 200)
            for registration_route in registration_routes:
                self.assertContains(response, reverse(registration_route))

    def test_pesquisa_atualizacao_e_exclusao_de_aluno(self):
        aluno = Aluno.objects.create(
            nome='Ana Silva',
            idade=16,
            email='ana@example.com',
            telefone='11999999999',
            endereco='Rua das Flores',
            matricula='A123',
            cpf='12345678901',
        )

        response = self.client.get(reverse('pesquisar_alunos'), {'q': 'Ana'})
        self.assertContains(response, 'Ana Silva')

        response = self.client.post(
            reverse('atualizar_alunos', args=[aluno.id]),
            {
                'nome': 'Ana Souza',
                'idade': 17,
                'email': 'ana.souza@example.com',
                'telefone': '11888888888',
                'endereco': 'Rua Nova',
                'matricula': 'A124',
                'cpf': '10987654321',
                'cnh': '00987654321',
                'rg': '987654321',
            },
        )
        self.assertRedirects(response, reverse('pesquisar_alunos'))
        aluno.refresh_from_db()
        self.assertEqual(aluno.nome, 'Ana Souza')

        response = self.client.post(reverse('excluir_alunos', args=[aluno.id]))
        self.assertRedirects(response, reverse('pesquisar_alunos'))
        self.assertFalse(Aluno.objects.filter(id=aluno.id).exists())
