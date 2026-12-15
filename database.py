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
def cadastrar_chamado(solicitante ,problema ,prioridade ,setor ):
    conexao = conectar()


    conexao.execute("""
        INSERT INTO chamados
        (solicitante,problema,prioridade,setor)
        VALUES (?,?,?,?)
    """, (solicitante,problema,prioridade,setor))

    conexao.commit()
    conexao.close()

# 4. Listar os chamados 
def listar_chamados():
    conexao = conectar()

    chamados = conexao.execute("""
        SELECT * FROM chamados
""").fetchall()

    conexao.close()

    return chamados

# 5. Consultar chamado pelo ID
def consultar_chamado(id_chamado):
    conexao = conectar()

    chamado = conexao.execute("""
        SELECT * FROM chamados
        WHERE id = ?
""", (id_chamado,)).fetchone()

    conexao.close()

    return chamado


# 6. Encerrar chamados 
def encerrar_chamado(id_chamado):
    conexao = conectar()

    cursor = conexao.execute("""
        UPDATE chamados
        SET status = 'Concluído'
        WHERE id = ? 
    """, (id_chamado,))

    conexao.commit()
    conexao.close()

    if  cursor.rowcount == 0:
        print("Chamado não encontrado.")
    else:
        print("Chamado encerrado com sucesso.")