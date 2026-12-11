import sqlite3

# 1. conexão com o banco de dados
def conectar():
    conexao = sqlite3.connect("chamados.db")
    return conexao

# 2. Criação da tabela
def criar_tabela():
    conexao = conectar()

    conexao.execute("""
        CREATE TABLE IF NOT EXISTS chamados(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            solicitante TEXT NOT NULL,
            problema TEXT NOT NULL,
            prioridade TEXT NOT NULL,
            setor TEXT NOT NULL,
            status TEXT DEFAULT 'Aberto'
        )
    """)

    conexao.commit()
    conexao.close()

# 3. Cadastro de chamados
def cadastrar_chamado(solicitante,problema,prioridade,setor, ):
    conexao = conectar()


    conexao.execute("""
        INSERT INTO chamados
        (solicitante,problema,prioridade,setor)
        VALUES (?,?,?,?)
    """, (solicitante,problema,prioridade,setor))

    conexao.commit()
    conexao.close()

# 4. Testes
criar_tabela()
    
cadastrar_chamado(

    "Victor",
    "computador não liga",
    "Alta",
    "Drogaria"

)

print("Chamado cadastrado com sucesso")