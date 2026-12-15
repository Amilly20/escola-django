from django.shortcuts import render, redirect, get_object_or_404
from .models import Disciplina
from professor.models import Professor

def listar(request):
    busca = request.GET.get('q', '').strip()
    if busca:
        disciplinas = Disciplina.objects.filter(nome__icontains=busca) | Disciplina.objects.filter(codigo__icontains=busca)
    else:
        disciplinas = Disciplina.objects.all()
    return render(request, 'disciplinas/listar.html', {
        'disciplinas': disciplinas,
        'busca': busca
    })

def cadastrar(request):
    professores = Professor.objects.all()
    if request.method == 'POST':
        Disciplina.objects.create(
            nome=request.POST.get('nome'),
            codigo=request.POST.get('codigo'),
            carga_horaria=request.POST.get('carga_horaria'),
            professor_id=request.POST.get('professor')
        )
        return redirect('listar_disciplinas')

    return render(request, 'disciplinas/cadastrar.html', {
        'professores': professores
    })

def editar(request, id):
    disciplina = get_object_or_404(Disciplina, id=id)
    professores = Professor.objects.all()

    if request.method == 'POST':
        disciplina.nome = request.POST.get('nome')
        disciplina.codigo = request.POST.get('codigo')
        disciplina.carga_horaria = request.POST.get('carga_horaria')
        disciplina.professor_id = request.POST.get('professor')
        disciplina.save()
        return redirect('listar_disciplinas')

    return render(request, 'disciplinas/editar.html', {
        'disciplina': disciplina,
        'professores': professores
    })

def excluir(request, id):
    disciplina = get_object_or_404(Disciplina, id=id)
    disciplina.delete()
    return redirect('listar_disciplinas')