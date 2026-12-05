"""Usuários da biblioteca: classe base Usuario e seus tipos."""

from abc import ABC, abstractmethod


class Usuario(ABC):

    def __init__(self, matricula, nome):
        self._matricula = matricula.upper()
        self._nome = nome
        self._emprestimos = []

    @property
    def matricula(self):
        return self._matricula

    @property
    def nome(self):
        return self._nome

    @property
    def emprestimos(self):
        return self._emprestimos

    @property
    def emprestimos_ativos(self):
        return [
            e for e in self._emprestimos
            if not e.devolvido
        ]

    @property
    @abstractmethod
    def limite_emprestimos(self):
        pass

    def __str__(self):
        return (
            f"{self.matricula} | {self.nome} | "
            f"{type(self).__name__} | "
            f"Empréstimos ativos: "
            f"{len(self.emprestimos_ativos)}/"
            f"{self.limite_emprestimos}"
        )


class Aluno(Usuario):

    @property
    def limite_emprestimos(self):
        return 3


class Professor(Usuario):

    @property
    def limite_emprestimos(self):
        return 5
