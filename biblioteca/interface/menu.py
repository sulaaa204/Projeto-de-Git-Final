"""Interface de terminal (menu interativo)."""

from datetime import date

from ..excecoes import BibliotecaError
from ..modelos import Aluno, DVD, Livro, Professor, Revista
from .demonstracao import Aplicacao


class Menu:

    def __init__(self, biblioteca):
        self.biblioteca = biblioteca
        self.aplicacao = Aplicacao(biblioteca)

    @staticmethod
    def ler_data(mensagem):
        entrada = input(mensagem).strip()

        if not entrada:
            return date.today()

        try:
            return date.fromisoformat(entrada)
        except ValueError:
            raise BibliotecaError(
                "Data inválida. Utilize o formato AAAA-MM-DD."
            )

    def listar_acervo(self):
        print("\n===== ACERVO =====")

        itens = self.biblioteca.listar_acervo()

        if not itens:
            print("Nenhum item cadastrado.")
            return

        for item in itens:
            print(item)

    def cadastrar_item(self):
        print("\n===== CADASTRAR ITEM =====")
        print("1 - Livro")
        print("2 - Revista")
        print("3 - DVD")

        tipo = input("Tipo: ").strip()
        codigo = input("Código: ").strip()
        titulo = input("Título: ").strip()

        if not codigo or not titulo:
            raise BibliotecaError(
                "Código e título são obrigatórios."
            )

        tipos = {
            "1": Livro,
            "2": Revista,
            "3": DVD
        }

        if tipo not in tipos:
            raise BibliotecaError("Tipo de item inválido.")

        item = tipos[tipo](codigo, titulo)
        self.biblioteca.cadastrar_item(item)

        print("Item cadastrado com sucesso!")

    def cadastrar_usuario(self):
        print("\n===== CADASTRAR USUÁRIO =====")
        print("1 - Aluno")
        print("2 - Professor")

        tipo = input("Tipo: ").strip()
        matricula = input("Matrícula: ").strip()
        nome = input("Nome: ").strip()

        if not matricula or not nome:
            raise BibliotecaError(
                "Matrícula e nome são obrigatórios."
            )

        tipos = {
            "1": Aluno,
            "2": Professor
        }

        if tipo not in tipos:
            raise BibliotecaError("Tipo de usuário inválido.")

        usuario = tipos[tipo](matricula, nome)
        self.biblioteca.cadastrar_usuario(usuario)

        print("Usuário cadastrado com sucesso!")

    def listar_usuarios(self):
        print("\n===== USUÁRIOS =====")

        usuarios = self.biblioteca.listar_usuarios()

        if not usuarios:
            print("Nenhum usuário cadastrado.")
            return

        for usuario in usuarios:
            print(usuario)

    def emprestar_item(self):
        print("\n===== REALIZAR EMPRÉSTIMO =====")

        codigo = input("Código do item: ").strip()
        matricula = input("Matrícula do usuário: ").strip()

        emprestimo = self.biblioteca.emprestar_item(
            codigo,
            matricula
        )

        print("\nEmpréstimo realizado com sucesso!")
        print(emprestimo)
        print(f"Data limite: {emprestimo.data_limite}")

    def devolver_item(self):
        print("\n===== DEVOLVER ITEM =====")

        codigo = input("Código do item: ").strip()

        data = self.ler_data(
            "Data de devolução (AAAA-MM-DD) "
            "ou Enter para hoje: "
        )

        emprestimo, multa = self.biblioteca.devolver_item(
            codigo,
            data
        )

        dias_atraso = max(
            0,
            (data - emprestimo.data_limite).days
        )

        print("\nDevolução realizada com sucesso!")
        print(f"Item: {emprestimo.item.titulo}")
        print(f"Data limite: {emprestimo.data_limite}")
        print(f"Data de devolução: {data}")
        print(f"Dias de atraso: {dias_atraso}")
        print(f"Multa: R$ {multa:.2f}")

    def listar_emprestimos(self):
        print("\n===== EMPRÉSTIMOS ATIVOS =====")

        emprestimos = (
            self.biblioteca.listar_emprestimos_ativos()
        )

        if not emprestimos:
            print("Nenhum empréstimo ativo.")
            return

        for emprestimo in emprestimos:
            print(emprestimo)

    def exibir_menu(self):
        print("\n" + "=" * 45)
        print("       SISTEMA DE BIBLIOTECA")
        print("=" * 45)
        print("1 - Listar acervo")
        print("2 - Cadastrar item")
        print("3 - Cadastrar usuário")
        print("4 - Listar usuários")
        print("5 - Emprestar item")
        print("6 - Devolver item")
        print("7 - Listar empréstimos ativos")
        print("8 - Demonstração automática")
        print("0 - Sair")
        print("=" * 45)

    def executar(self):
        acoes = {
            "1": self.listar_acervo,
            "2": self.cadastrar_item,
            "3": self.cadastrar_usuario,
            "4": self.listar_usuarios,
            "5": self.emprestar_item,
            "6": self.devolver_item,
            "7": self.listar_emprestimos,
            "8": self.aplicacao.executar_demonstracao,
        }

        while True:
            self.exibir_menu()

            opcao = input("Escolha uma opção: ").strip()

            if opcao == "0":
                print("Encerrando o sistema...")
                break

            try:
                acao = acoes.get(opcao)

                if acao:
                    acao()
                else:
                    print("Opção inválida!")

            except BibliotecaError as erro:
                print(f"\nERRO: {erro}")

            except (KeyboardInterrupt, EOFError):
                print("\nOperação cancelada.")

            input("\nPressione ENTER para continuar...")
