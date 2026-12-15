from django.shortcuts import render, redirect, get_object_or_404
from .models import Matricula
from alunos.models import Aluno
from disciplinas.models import Disciplina

def listar(request):
    busca = request.GET.get('q', '').strip()
    if busca:
        matriculas = Matricula.objects.filter(aluno__nome__icontains=busca) | Matricula.objects.filter(disciplina__nome__icontains=busca)
    else:
        matriculas = Matricula.objects.all()
    return render(request, 'matriculas/listar.html', {
        'matriculas': matriculas,
        'busca': busca
    })

def cadastrar(request):
    alunos = Aluno.objects.all()
    disciplinas = Disciplina.objects.all()
    if request.method == 'POST':
        Matricula.objects.create(
            aluno_id=request.POST.get('aluno'),
            disciplina_id=request.POST.get('disciplina'),
            status=request.POST.get('status', 'Ativa')
        )
        return redirect('listar_matriculas')

    return render(request, 'matriculas/cadastrar.html', {
        'alunos': alunos,
        'disciplinas': disciplinas
    })

def editar(request, id):
    matricula = get_object_or_404(Matricula, id=id)
    alunos = Aluno.objects.all()
    disciplinas = Disciplina.objects.all()

    if request.method == 'POST':
        matricula.aluno_id = request.POST.get('aluno')
        matricula.disciplina_id = request.POST.get('disciplina')
        matricula.status = request.POST.get('status')
        matricula.save()
        return redirect('listar_matriculas')

    return render(request, 'matriculas/editar.html', {
        'matricula': matricula,
        'alunos': alunos,
        'disciplinas': disciplinas
    })

def excluir(request, id):
    matricula = get_object_or_404(Matricula, id=id)
    matricula.delete()
    return redirect('listar_matriculas')