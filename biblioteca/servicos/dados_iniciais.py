"""Criação da biblioteca com dados de exemplo para testes."""

from ..modelos import Aluno, DVD, Livro, Professor, Revista
from .biblioteca import Biblioteca


def criar_biblioteca():
    biblioteca = Biblioteca()

    # Itens iniciais
    biblioteca.cadastrar_item(Livro("L001", "Python: Fundamentos"))
    biblioteca.cadastrar_item(Livro("L002", "Estrutura de Dados"))
    biblioteca.cadastrar_item(Revista("R001", "Revista de Tecnologia"))
    biblioteca.cadastrar_item(DVD("D001", "Introdução à Programação"))

    # Usuários iniciais
    biblioteca.cadastrar_usuario(Aluno("2024001", "João da Silva"))
    biblioteca.cadastrar_usuario(Professor("P001", "Maria Oliveira"))

    return biblioteca
