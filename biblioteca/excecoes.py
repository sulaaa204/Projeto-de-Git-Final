"""Exceções do sistema de biblioteca."""


class BibliotecaError(Exception):
    """Exceção base do sistema de biblioteca."""


class ItemNaoEncontradoError(BibliotecaError):
    pass


class UsuarioNaoEncontradoError(BibliotecaError):
    pass


class ItemIndisponivelError(BibliotecaError):
    pass


class LimiteEmprestimosError(BibliotecaError):
    pass


class CadastroDuplicadoError(BibliotecaError):
    pass


class EmprestimoNaoEncontradoError(BibliotecaError):
    pass
