"""Regras de negócio: acervo, usuários, empréstimos e devoluções."""

from ..excecoes import (
    CadastroDuplicadoError,
    EmprestimoNaoEncontradoError,
    ItemIndisponivelError,
    ItemNaoEncontradoError,
    LimiteEmprestimosError,
    UsuarioNaoEncontradoError,
)
from ..modelos import Emprestimo


class Biblioteca:

    def __init__(self):
        self._acervo = {}
        self._usuarios = {}
        self._emprestimos = []

    def cadastrar_item(self, item):
        codigo = item.codigo.upper()

        if codigo in self._acervo:
            raise CadastroDuplicadoError(
                "Já existe um item com esse código."
            )

        self._acervo[codigo] = item

    def cadastrar_usuario(self, usuario):
        matricula = usuario.matricula.upper()

        if matricula in self._usuarios:
            raise CadastroDuplicadoError(
                "Já existe um usuário com essa matrícula."
            )

        self._usuarios[matricula] = usuario

    def buscar_item(self, codigo):
        item = self._acervo.get(codigo.upper())

        if item is None:
            raise ItemNaoEncontradoError(
                "Item não encontrado."
            )

        return item

    def buscar_usuario(self, matricula):
        usuario = self._usuarios.get(matricula.upper())

        if usuario is None:
            raise UsuarioNaoEncontradoError(
                "Usuário não encontrado."
            )

        return usuario

    def emprestar_item(self, codigo, matricula, data=None):
        item = self.buscar_item(codigo)
        usuario = self.buscar_usuario(matricula)

        if item.emprestado:
            raise ItemIndisponivelError(
                "Este item já está emprestado."
            )

        if len(usuario.emprestimos_ativos) >= usuario.limite_emprestimos:
            raise LimiteEmprestimosError(
                "Usuário atingiu o limite de empréstimos."
            )

        emprestimo = Emprestimo(item, usuario, data)

        item.emprestado = True
        usuario.emprestimos.append(emprestimo)
        self._emprestimos.append(emprestimo)

        return emprestimo

    def devolver_item(self, codigo, data=None):
        item = self.buscar_item(codigo)

        if not item.emprestado:
            raise EmprestimoNaoEncontradoError(
                "Este item não possui empréstimo ativo."
            )

        for emprestimo in self._emprestimos:
            if emprestimo.item.codigo == item.codigo:
                if not emprestimo.devolvido:
                    multa = emprestimo.devolver(data)
                    return emprestimo, multa

        raise EmprestimoNaoEncontradoError(
            "Empréstimo ativo não encontrado."
        )

    def listar_acervo(self):
        return list(self._acervo.values())

    def listar_usuarios(self):
        return list(self._usuarios.values())

    def listar_emprestimos_ativos(self):
        return [
            e for e in self._emprestimos
            if not e.devolvido
        ]
