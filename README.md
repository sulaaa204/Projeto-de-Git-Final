
# Sistema de Biblioteca — POO em Python

Sistema de gerenciamento de biblioteca desenvolvido em Python, utilizando exclusivamente os conceitos de **Programação Orientada a Objetos (POO)** e recursos da biblioteca padrão da linguagem.

O projeto permite gerenciar o acervo, cadastrar usuários, realizar empréstimos e devoluções, além de calcular multas por atraso de acordo com o tipo de item.

## Funcionalidades

- Cadastro de livros, revistas e DVDs.
- Cadastro de alunos e professores.
- Listagem dos itens disponíveis e emprestados.
- Controle de empréstimos e devoluções.
- Cálculo automático de multas por atraso.
- Limitação da quantidade de empréstimos por usuário.
- Identificação de itens já emprestados.
- Validação de cadastros duplicados.
- Tratamento de operações inválidas por meio de exceções.
- Demonstração automática das funcionalidades.

## Tecnologias utilizadas

- **Python 3.10 ou superior**
- Biblioteca padrão do Python.
- Programação Orientada a Objetos.

Não são necessárias bibliotecas externas.

## Como executar

### 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
```

### 2. Acessar a pasta do projeto

```bash
cd Projeto-de-Git
```

### 3. Executar o programa

```bash
python main.py
```

O programa será iniciado no terminal e apresentará um menu interativo.

## Menu do sistema

| Opção | Operação |
|:---:|---|
| 1 | Listar acervo |
| 2 | Cadastrar item |
| 3 | Cadastrar usuário |
| 4 | Listar usuários e empréstimos |
| 5 | Realizar empréstimo |
| 6 | Realizar devolução |
| 7 | Listar empréstimos ativos |
| 8 | Executar demonstração automática |
| 0 | Encerrar o sistema |

## Regras de negócio

### Prazos e multas

Cada tipo de item possui um prazo de empréstimo e um valor de multa específico.

| Tipo de item | Prazo | Multa por dia |
|---|:---:|:---:|
| Livro | 14 dias | R$ 1,50 |
| Revista | 7 dias | R$ 1,00 |
| DVD | 3 dias | R$ 3,00 |

A multa é calculada considerando a quantidade de dias de atraso após a data limite de devolução.

### Limites de empréstimos

Os usuários possuem limites diferentes de empréstimos simultâneos.

| Tipo de usuário | Limite |
|---|:---:|
| Aluno | 3 itens |
| Professor | 5 itens |

### Validações

O sistema impede:

- Empréstimo de itens que já estão emprestados.
- Operações com itens inexistentes.
- Operações com usuários inexistentes.
- Empréstimos acima do limite permitido.
- Cadastros com códigos ou matrículas duplicados.
- Devoluções de itens sem empréstimos ativos.
- Datas de devolução anteriores à data do empréstimo.

## Estrutura de pastas

```text
.
├── main.py                      # Ponto de entrada
└── biblioteca/
    ├── excecoes.py              # BibliotecaError e exceções derivadas
    ├── modelos/
    │   ├── item.py              # Item (abstrata), Livro, Revista, DVD
    │   ├── usuario.py           # Usuario (abstrata), Aluno, Professor
    │   └── emprestimo.py        # Emprestimo e cálculo de multa
    ├── servicos/
    │   ├── biblioteca.py        # Biblioteca (regras de negócio)
    │   └── dados_iniciais.py    # Itens e usuários de exemplo
    └── interface/
        ├── menu.py              # Menu interativo no terminal
        └── demonstracao.py      # Aplicacao (demonstração automática)
```

## Estrutura das classes

O projeto foi organizado utilizando classes para representar as entidades e responsabilidades do sistema.

| Classe | Responsabilidade |
|---|---|
| `Item` | Classe abstrata que representa os itens do acervo. |
| `Livro` | Representa livros e suas regras de empréstimo. |
| `Revista` | Representa revistas e suas regras de empréstimo. |
| `DVD` | Representa DVDs e suas regras de empréstimo. |
| `Usuario` | Classe base para os usuários da biblioteca. |
| `Aluno` | Representa alunos, com limite de 3 empréstimos. |
| `Professor` | Representa professores, com limite de 5 empréstimos. |
| `Emprestimo` | Gerencia empréstimos, devoluções e multas. |
| `Biblioteca` | Coordena o acervo, os usuários e os empréstimos. |
| `Menu` | Gerencia a interação com o usuário pelo terminal. |
| `Aplicacao` | Executa a demonstração automática. |

### Tratamento de exceções

O sistema possui uma classe base `BibliotecaError` e exceções derivadas para tratar situações específicas:

- `ItemNaoEncontradoError`
- `UsuarioNaoEncontradoError`
- `ItemIndisponivelError`
- `LimiteEmprestimosError`
- `CadastroDuplicadoError`
- `EmprestimoNaoEncontradoError`

## Conceitos de POO aplicados

O desenvolvimento utiliza os principais pilares da Programação Orientada a Objetos:

- **Abstração:** utilização de classes abstratas para definir estruturas comuns.
- **Encapsulamento:** proteção e controle do acesso aos atributos das classes.
- **Herança:** reutilização de características entre classes relacionadas.
- **Polimorfismo:** implementação de comportamentos específicos para cada tipo de item e usuário.

Também são utilizadas propriedades (`@property`), métodos especiais e tratamento de exceções.

## Dados iniciais

Para facilitar os testes, o sistema inicia com quatro itens e dois usuários cadastrados.

**Itens:**

| Código | Tipo | Título |
|---|---|---|
| L001 | Livro | Python: Fundamentos |
| L002 | Livro | Estrutura de Dados |
| R001 | Revista | Revista de Tecnologia |
| D001 | DVD | Introdução à Programação |

**Usuários:**

| Matrícula | Tipo | Nome |
|---|---|---|
| 2024001 | Aluno | João da Silva |
| P001 | Professor | Maria Oliveira |

Os códigos dos itens e as matrículas não diferenciam letras maiúsculas de minúsculas.

## Testando as multas

Para testar o cálculo de multas:

1. Execute o programa.
2. Escolha a opção `5` para realizar um empréstimo.
3. Informe o código de um item e a matrícula de um usuário.
4. Escolha a opção `6` para devolver o item.
5. Informe uma data posterior ao prazo de empréstimo.

Exemplo de data para simular atraso:

```text
2026-12-30
```

Também é possível utilizar a opção `8` para executar uma demonstração automática de empréstimo, atraso e devolução.

## Observações

- Os dados são armazenados apenas em memória.
- Ao encerrar o programa, os dados cadastrados são perdidos.
- Não há necessidade de configurar banco de dados.
- O sistema foi desenvolvido com finalidade acadêmica e didática.

---

**Projeto desenvolvido para praticar Programação Orientada a Objetos utilizando Python.**
