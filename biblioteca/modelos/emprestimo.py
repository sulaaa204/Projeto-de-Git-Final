"""Empréstimo de um item para um usuário, com cálculo de multa."""

from datetime import date, timedelta

from ..excecoes import BibliotecaError


class Emprestimo:

    def __init__(self, item, usuario, data_emprestimo=None):
        self._item = item
        self._usuario = usuario
        self._data_emprestimo = data_emprestimo or date.today()
        self._data_devolucao = None

    @property
    def item(self):
        return self._item

    @property
    def usuario(self):
        return self._usuario

    @property
    def data_emprestimo(self):
        return self._data_emprestimo

    @property
    def data_devolucao(self):
        return self._data_devolucao

    @property
    def data_limite(self):
        return self.data_emprestimo + timedelta(
            days=self.item.prazo_dias
        )

    @property
    def devolvido(self):
        return self._data_devolucao is not None

    def calcular_multa(self, data_devolucao=None):
        data = data_devolucao or self.data_devolucao

        if data is None:
            data = date.today()

        atraso = (data - self.data_limite).days

        if atraso <= 0:
            return 0.0

        return atraso * self.item.multa_dia

    def devolver(self, data_devolucao=None):
        data = data_devolucao or date.today()

        if data < self.data_emprestimo:
            raise BibliotecaError(
                "A data de devolução não pode ser anterior "
                "à data do empréstimo."
            )

        if self.devolvido:
            raise BibliotecaError(
                "Este empréstimo já foi devolvido."
            )

        self._data_devolucao = data
        self.item.emprestado = False

        return self.calcular_multa()

    def __str__(self):
        status = "Devolvido" if self.devolvido else "Ativo"

        return (
            f"{self.item.codigo} - {self.item.titulo} | "
            f"Usuário: {self.usuario.nome} | "
            f"Empréstimo: {self.data_emprestimo} | "
            f"Prazo: {self.data_limite} | "
            f"Status: {status}"
        )
