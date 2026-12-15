from django.shortcuts import render, redirect, get_object_or_404
from .models import Professor


def cadastrar(request):
    erro = None
    prof_cadastrado = None

    if request.method == 'POST':
        nome = request.POST.get('nome', '').strip()
        disciplina = request.POST.get('disciplina', '').strip()
        email = request.POST.get('email', '').strip()
        telefone = request.POST.get('telefone', '').strip()

        if nome and disciplina and email and telefone:
            prof_cadastrado = Professor.objects.create(
                nome=nome,
                disciplina=disciplina,
                email=email,
                telefone=telefone
            )
        else:
            erro = 'Preencha todos os campos!'

    return render(request, 'professor/cadastrar.html', {
        'professor': prof_cadastrado,
        'erro': erro
    })


def listar(request):
    busca = request.GET.get('q', '').strip()
    if busca:
        professores = Professor.objects.filter(nome__icontains=busca) | Professor.objects.filter(disciplina__icontains=busca)
    else:
        professores = Professor.objects.all()
    return render(request, 'professor/listar.html', {
        'professores': professores,
        'busca': busca
    })


def editar(request, id):
    professor = get_object_or_404(Professor, id=id)

    if request.method == 'POST':
        professor.nome = request.POST.get('nome')
        professor.disciplina = request.POST.get('disciplina')
        professor.email = request.POST.get('email')
        professor.telefone = request.POST.get('telefone')
        professor.save()

        return redirect('listar_professores')

    return render(request, 'professor/editar.html', {
        'professor': professor
    })


def excluir(request, id):
    professor = get_object_or_404(Professor, id=id)
    professor.delete()
    return redirect('listar_professores')