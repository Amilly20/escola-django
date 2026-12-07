from django.shortcuts import get_object_or_404, redirect, render
from .models import Aluno


def inicio(request):
    return render(request, 'alunos/inicio.html')


def cadastrar(request):
    aluno_cadastrado = None
    if request.method == 'POST':
        aluno_cadastrado = Aluno.objects.create(
            nome=request.POST.get('nome'),
            idade=request.POST.get('idade'),
            email=request.POST.get('email'),
            telefone=request.POST.get('telefone'),
            endereco=request.POST.get('endereco'),
            matricula=request.POST.get('matricula'),
            cpf=request.POST.get('cpf'),
            cnh=request.POST.get('cnh'),
            rg=request.POST.get('rg')
        )
    return render(request, 'alunos/cadastrar.html', {'aluno': aluno_cadastrado})

def listar(request):
    alunos = Aluno.objects.all()
    return render(request, 'alunos/listar.html', {'alunos': alunos})

def pesquisar(request):
    termo = request.GET.get('q', '').strip()
    alunos = Aluno.objects.filter(nome__icontains=termo) if termo else Aluno.objects.all()
    return render(request, 'alunos/pesquisar.html', {'alunos': alunos, 'termo': termo})

def atualizar(request, id):
    aluno = get_object_or_404(Aluno, id=id)
    if request.method == 'POST':
        aluno.nome = request.POST.get('nome')
        aluno.email = request.POST.get('email')
        aluno.idade = request.POST.get('idade')
        aluno.telefone = request.POST.get('telefone')
        aluno.endereco = request.POST.get('endereco')
        aluno.matricula = request.POST.get('matricula')
        aluno.cpf = request.POST.get('cpf')
        aluno.cnh = request.POST.get('cnh', '')
        aluno.rg = request.POST.get('rg', '')
        aluno.save()
        return redirect('pesquisar_alunos')

    return render(request, 'alunos/atualizar.html',
                  {'aluno': aluno})

def excluir(request, id):
    aluno = get_object_or_404(Aluno, id=id)
    if request.method == 'POST':
        aluno.delete()
        return redirect('pesquisar_alunos')
    return render(request, 'alunos/excluir.html', {'aluno': aluno})