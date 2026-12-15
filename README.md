# Sistema de Chamados TI

Sistema desenvolvido em Python para gerenciamento de chamados de suporte técnico, utilizando SQLite para armazenamento de dados.

## Tecnologias utilizadas

- Python
- SQLite
- Git
- GitHub

## Funcionalidades implementadas

- Cadastro de chamados.
- Geração automática de ID.
- Definição de prioridade (baixa, média, alta e urgente).
- Identificação do setor responsável.
- Listagem de chamados.
- Consulta de chamados pelo ID.
- Encerramento de chamados.
- Controle de status (Aberto e Concluído).
- Persistência dos dados em banco SQLite.

## Estrutura do projeto

- `mainsqlite.py`: arquivo principal, responsável pelo menu e interação com o usuário.
- `database.py`: responsável pela conexão, criação da tabela e operações no banco de dados.
- `chamados.db`: banco de dados SQLite.
- `versao JSon/`: contém a versão inicial do projeto, desenvolvida utilizando arquivos JSON.

## Evolução do projeto

O projeto começou utilizando arquivos JSON para armazenar os chamados. Posteriormente, evoluiu para SQLite, permitindo uma estrutura mais organizada para armazenamento e consulta dos dados.

## Próximas etapas

- Desenvolvimento de uma API REST.
- Criação de uma interface gráfica.
- Implementação de testes.
- Melhorias na estrutura e organização do código.

## Objetivo

Projeto desenvolvido para praticar programação Python, lógica de programação, manipulação de banco de dados e conceitos de desenvolvimento de software.
