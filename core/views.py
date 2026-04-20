from django.shortcuts import render


def index(request):
    return render(request, "index.html")


def login(request):
    return render(request, "login.html")


def cadastrar_equipe(request):
    return render(request, "cadastrar_equipe.html")


def cadastrar_funcionario(request):
    return render(request, "cadastrar_funcionario.html")


def contato(request):
    return render(request, "contato.html")
