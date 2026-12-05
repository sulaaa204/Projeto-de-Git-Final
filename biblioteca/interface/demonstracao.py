"""Demonstração automática de empréstimo, atraso e devolução."""

from datetime import timedelta


class Aplicacao:

    def __init__(self, biblioteca):
        self.biblioteca = biblioteca

    def executar_demonstracao(self):
        print("\n===== DEMONSTRAÇÃO AUTOMÁTICA =====")

        item = self.biblioteca.buscar_item("L001")
        usuario = self.biblioteca.buscar_usuario("2024001")

        if item.emprestado:
            print("O item L001 já está emprestado.")
            print("Demonstração não pode ser executada.")
            return

        emprestimo = self.biblioteca.emprestar_item(
            item.codigo,
            usuario.matricula
        )

        print("\nEmpréstimo realizado:")
        print(emprestimo)

        data_simulada = (
            emprestimo.data_limite + timedelta(days=3)
        )

        emprestimo_devolvido, multa = (
            self.biblioteca.devolver_item(
                item.codigo,
                data_simulada
            )
        )

        print("\nDevolução realizada:")
        print(f"Data: {data_simulada}")
        print("Dias de atraso: 3")
        print(f"Multa: R$ {multa:.2f}")

        print("\n===== FIM DA DEMONSTRAÇÃO =====")
