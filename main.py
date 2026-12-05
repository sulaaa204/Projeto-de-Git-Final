"""Ponto de entrada do Sistema de Biblioteca."""

from biblioteca.interface import Menu
from biblioteca.servicos import criar_biblioteca


def main():
    biblioteca = criar_biblioteca()
    Menu(biblioteca).executar()


if __name__ == "__main__":
    main()
