"""Itens do acervo: classe abstrata Item e seus tipos."""

from abc import ABC, abstractmethod


class Item(ABC):

    def __init__(self, codigo, titulo):
        self._codigo = codigo.upper()
        self._titulo = titulo
        self._emprestado = False

    @property
    def codigo(self):
        return self._codigo

    @property
    def titulo(self):
        return self._titulo

    @property
    def emprestado(self):
        return self._emprestado

    @emprestado.setter
    def emprestado(self, valor):
        self._emprestado = valor

    @property
    @abstractmethod
    def prazo_dias(self):
        pass

    @property
    @abstractmethod
    def multa_dia(self):
        pass

    @property
    @abstractmethod
    def tipo(self):
        pass

    def __str__(self):
        status = "Emprestado" if self.emprestado else "Disponível"

        return (
            f"{self.codigo} | {self.titulo} | "
            f"{self.tipo} | {status}"
        )


class Livro(Item):

    @property
    def prazo_dias(self):
        return 14

    @property
    def multa_dia(self):
        return 1.50

    @property
    def tipo(self):
        return "Livro"


class Revista(Item):

    @property
    def prazo_dias(self):
        return 7

    @property
    def multa_dia(self):
        return 1.00

    @property
    def tipo(self):
        return "Revista"


class DVD(Item):

    @property
    def prazo_dias(self):
        return 3

    @property
    def multa_dia(self):
        return 3.00

    @property
    def tipo(self):
        return "DVD"
