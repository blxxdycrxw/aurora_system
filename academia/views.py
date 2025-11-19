from django.shortcuts import render, redirect, get_object_or_404
from .models import Curso

def lista_cursos(request):
    cursos = Curso.objects.all()
    return render(request, 'academia/lista_cursos.html', {'cursos': cursos})

def criar_curso(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        codigo = request.POST.get('codigo')
        duracao_meses = request.POST.get('duracao_meses')
        descricao = request.POST.get('descricao')
        ativo = request.POST.get('ativo') == 'on'  # Checkbox returns 'on' if checked

        Curso.objects.create(
            nome=nome,
            codigo=codigo,
            duracao_meses=duracao_meses,
            descricao=descricao,
            ativo=ativo
        )
        return redirect('lista_cursos')

    return render(request, 'academia/criar_curso.html')


def editar_curso(request, id):
    curso = get_object_or_404(Curso, id=id)

    if request.method == 'POST':
        curso.nome = request.POST.get('nome')
        curso.codigo = request.POST.get('codigo')
        curso.duracao_meses = request.POST.get('duracao_meses')
        curso.descricao = request.POST.get('descricao')
        curso.ativo = request.POST.get('ativo') == 'on'
        curso.save()

        return redirect('lista_cursos')

    return render(request, 'academia/editar_curso.html', {'curso': curso})


def excluir_curso(request, id):
    curso = get_object_or_404(Curso, id=id)
    curso.delete()
    return redirect('lista_cursos')