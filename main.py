
import json

try:
    with open("chamados.json", "r", encoding="utf-8") as arquivo:
        chamados = json.load(arquivo)

except FileNotFoundError:
    chamados = []


def salvar_chamados():
    with open("chamados.json", "w", encoding="utf-8") as arquivo:
        json.dump(chamados, arquivo, ensure_ascii=False, indent=4)


print("======= SISTEMA DE CHAMADOS =======")

while True:

    print("1 - CADASTRAR CHAMADO.")
    print("2 - LISTAR CHAMADOS.")
    print("3 - CONSULTAR CHAMADO PELO ID.")
    print("4 - ENCERRAR SISTEMA.")
    print("5 - ENCERRAR CHAMADO.")

    opcao = input("Escolha uma das opções: ")

    if opcao == "1":

        id_chamados = len(chamados) + 1
        status = "Aberto"
        solicitante = input("Digite o seu nome: ")
        problema = input("Descreva o seu problema: ")

        prioridade = input(
            "A prioridade é baixa, média, alta ou urgente? "
        ).lower()

        while prioridade not in ["baixa", "média", "alta", "urgente"]:
            print("Prioridade inválida!")
            prioridade = input("Digite novamente: ").lower()

        setor = input("Qual o setor responsável pelo chamado? ")

        chamado = {
            "id": id_chamados,
            "status": status,
            "solicitante": solicitante,
            "prioridade": prioridade,
            "problema": problema,
            "setor": setor
        }

        chamados.append(chamado)
        salvar_chamados()

        print("Chamado cadastrado com sucesso!")

    elif opcao == "2":

        print("LISTA DE CHAMADOS")

        if len(chamados) == 0:
            print("Não há chamados cadastrados.")

        else:
            for chamado in chamados:
                print("ID:", chamado["id"])
                print("Status:", chamado["status"])
                print("Solicitante:", chamado["solicitante"])
                print("Problema:", chamado["problema"])
                print("Prioridade:", chamado["prioridade"])
                print("Setor:", chamado["setor"])
                print("------------------------")

    elif opcao == "3":

        try:
            id_busca = int(input("Digite o ID do chamado: "))

        except ValueError:
            print("Digite apenas números!")
            continue

        encontrado = False

        for chamado in chamados:

            if chamado["id"] == id_busca:

                print("CHAMADO ENCONTRADO")
                print("ID:", chamado["id"])
                print("Status:", chamado["status"])
                print("Problema:", chamado["problema"])
                print("Prioridade:", chamado["prioridade"])
                print("Setor:", chamado["setor"])

                encontrado = True
                break

        if encontrado == False:
            print("Chamado não encontrado.")

    elif opcao == "4":

        print("Encerrando o sistema...")
        break

    elif opcao == "5":

        try:
            id_encerrar = int(input("Digite o ID do chamado: "))

        except ValueError:
            print("Digite apenas números!")
            continue

        encontrado = False

        for chamado in chamados:

            if chamado["id"] == id_encerrar:

                encontrado = True

                if chamado["status"] == "Concluído":
                    print("Este chamado já foi concluído.")

                else:
                    chamado["status"] = "Concluído"
                    salvar_chamados()

                    print("Chamado encerrado com sucesso.")

                break

        if encontrado == False:
            print("Chamado não encontrado.")

    else:
        print("Opção inválida!")
