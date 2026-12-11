# Sistema de Chamados

Sistema de gerenciamento de chamados desenvolvido em Python como projeto prático de estudos e desenvolvimento de lógica de programação.

## Sobre o projeto

O sistema permite cadastrar, consultar, listar e encerrar chamados, armazenando as informações em um arquivo JSON (e futuramente em um banco de dados)  para que os dados permaneçam salvos mesmo após fechar o programa.

## Tecnologias utilizadas

- Python
- JSON
- Git
- GitHub

## Banco de dados

- SQLite

O projeto está em processo de migração do armazenamento em arquivos JSON para um banco de dados SQLite.

### Implementações realizadas
- Criação da conexão com o banco de dados utilizando `sqlite3`.
- Criação da tabela `chamados`.
- Definição dos campos: ID, solicitante, problema, prioridade, setor e status.
- Implementação da função para cadastrar chamados utilizando `INSERT INTO`.
- Implementação inicial da função de listagem utilizando `SELECT`.

### Estrutura do banco
A tabela `chamados` possui os seguintes campos:

| Campo | Tipo |
|---|---|
| id | INTEGER |
| solicitante | TEXT |
| problema | TEXT |
| prioridade | TEXT |
| setor | TEXT |
| status | TEXT |

### Próximas etapas
- Integrar as operações do SQLite ao menu principal.
- Implementar consulta de chamados por ID.
- Implementar atualização do status dos chamados.
- Concluir a migração das funcionalidades do JSON para SQLite.


## Funcionalidades

- Cadastro de chamados.
- Listagem de todos os chamados.
- Consulta de chamados pelo ID.
- Definição de prioridade: baixa, média, alta ou urgente.
- Identificação do setor responsável.
- Encerramento de chamados.
- Armazenamento persistente dos dados em JSON.

## Como executar

1. Tenha o Python instalado.
2. Clone este repositório.
3. Abra a pasta do projeto no terminal.
4. Execute:

```bash
python main.py
```

## Estrutura do projeto

```text
sistema-de-chamados/
├── main.py
├── chamados.json
└── README.md
```

## Objetivo

Projeto desenvolvido para praticar programação em Python, manipulação de arquivos JSON, estruturas de dados, funções e versionamento de código com Git e GitHub.
