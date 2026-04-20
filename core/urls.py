from django.urls import path
from core.views import index, login, cadastrar_equipe, cadastrar_funcionario, contato

urlpatterns = [
    path("", index, name="index"),
    path("login", login, name="login"),
    path("cadastrar_equipe", cadastrar_equipe, name="cadastrar-equipe"),
    path("cadastrar_funcionario", cadastrar_funcionario, name="cadastrar-funcionario"),
    path("contato", contato, name="contato"),
]
