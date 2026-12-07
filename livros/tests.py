from django.test import TestCase
from django.urls import reverse

from .models import Livro


class LivroCrudTests(TestCase):
    def livro_data(self):
        return {
            'titulo': 'O cortiço',
            'autor': 'Aluísio Azevedo',
            'editora': 'Editora Exemplo',
            'ano_publicacao': '1890',
            'isbn': '9781234567890',
        }

    def test_cadastra_livro_com_dados_validos(self):
        response = self.client.post(reverse('cadastrar_livro'), self.livro_data())

        self.assertRedirects(response, reverse('listar_livros'))
        self.assertEqual(Livro.objects.count(), 1)

    def test_nao_cadastra_livro_com_ano_invalido(self):
        dados = self.livro_data()
        dados['ano_publicacao'] = 'ano'

        response = self.client.post(reverse('cadastrar_livro'), dados)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Informe um número inteiro.')
        self.assertEqual(Livro.objects.count(), 0)

    def test_nao_cadastra_livro_com_formulario_vazio(self):
        response = self.client.post(reverse('cadastrar_livro'))

        self.assertIn('titulo', response.context['form'].errors)
        self.assertEqual(Livro.objects.count(), 0)

    def test_edita_e_exclui_livro(self):
        livro = Livro.objects.create(**{
            **self.livro_data(),
            'ano_publicacao': 1890,
        })

        response = self.client.post(
            reverse('atualizar_livro', args=[livro.id]),
            {**self.livro_data(), 'titulo': 'O cortiço (edição nova)'},
        )
        self.assertRedirects(response, reverse('listar_livros'))
        livro.refresh_from_db()
        self.assertEqual(livro.titulo, 'O cortiço (edição nova)')

        response = self.client.get(reverse('excluir_livro', args=[livro.id]))
        self.assertContains(response, 'Tem certeza')
        self.assertTrue(Livro.objects.filter(id=livro.id).exists())

        response = self.client.post(reverse('excluir_livro', args=[livro.id]))
        self.assertRedirects(response, reverse('listar_livros'))
        self.assertFalse(Livro.objects.filter(id=livro.id).exists())

    def test_pagina_inicial_aponta_para_livros(self):
        response = self.client.get(reverse('inicio'))

        self.assertContains(response, reverse('listar_livros'))
        self.assertContains(response, reverse('cadastrar_livro'))
