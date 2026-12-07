from django.shortcuts import get_object_or_404, redirect, render

from .forms import LivroForm
from .models import Livro


def cadastrar(request):
    data = request.POST if request.method == 'POST' else None
    form = LivroForm(data)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('listar_livros')
    return render(request, 'livros/cadastrar.html', {'form': form})


def listar(request):
    livros = Livro.objects.all().order_by('titulo')
    return render(request, 'livros/listar.html', {'livros': livros})


def atualizar(request, id):
    livro = get_object_or_404(Livro, id=id)
    data = request.POST if request.method == 'POST' else None
    form = LivroForm(data, instance=livro)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('listar_livros')
    return render(request, 'livros/atualizar.html', {'form': form, 'livro': livro})


def excluir(request, id):
    livro = get_object_or_404(Livro, id=id)
    if request.method == 'POST':
        livro.delete()
        return redirect('listar_livros')
    return render(request, 'livros/excluir.html', {'livro': livro})