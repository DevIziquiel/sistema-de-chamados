from database import (
    criar_tabela,
    cadastrar_chamado,
    listar_chamados,
    consultar_chamado,
    encerrar_chamado
)

criar_tabela()

print("====SISTEMA DE CHAMADOS===")

while True:
        print("\n 1. CADASTRAR CHAMADO. ")
        print(" 2. LISTAR CHAMADOS. ")
        print(" 3. CONSULTAR CHAMADO PELO ID. ")
        print(" 4. ENCERRAR CHAMADO. ")
        print(" 5. ENCERRAR O SISTEMA. ")

        opcao = (input("Escolha uma das opções:"))

        if opcao == "1":
            solicitante = input("Digite o seu nome: ")
            problema = input("Descreva o seu problema: ")
            prioridade = input("Qual a prioridade do seu chamado (baixa, média, alta ou urgente) ? ").lower()

            while prioridade not in ["baixa", "média", "alta", "urgente"]:
                  print("Prioridade inválida")
                  prioridade = input("Digite novamente: ").lower()

            setor = input("Qual o setor referente ao chamado? ")

            cadastrar_chamado(
                solicitante,
                problema,
                prioridade,
                setor
        )
              
            print("CHAMADO CADASTRADO COM SUCESSO!!!")

        
        elif opcao == "2":
            
            chamados = listar_chamados()

            if len(chamados) == 0:
                  print("Não há chamados cadastrados.")

            else:
                  print("\n===LISTA DE CHAMADOS===")

                  for chamado in chamados:
                        print("ID: ", chamado[0])
                        print("Solicitante: ", chamado [1])
                        print("Descrição do problema: ",chamado[2])
                        print("Prioridade: ",chamado[3])
                        print("Setor: ",chamado[4])
                        print("Status: ",chamado[5])
                        print("--------------------------")

        elif opcao == "3":
            
            try:
              id_busca = int(input("Digite o ID do chamado: "))

            except ValueError:
             print("Digite apenas números!")
             continue

            chamado = consultar_chamado (id_busca) 

            if chamado is None:
                 print("Chamado não encontrado.")

            else:
                print("\n===== CHAMADO ENCONTRADO =====")
                print("ID: ", chamado[0])
                print("Solicitante: ",chamado[1])
                print("problema: ", chamado[2])
                print("Prioridade: ", chamado[3])               
                print("Setor: ", chamado[4])
                print("Status: ", chamado[5])

        elif opcao == "4": 
             try:
                  id_encerrar = int(input("Digite o ID do chamado: "))

             except ValueError:
                  print("Digite apenas números!")
                  continue
             
             encerrar_chamado(id_encerrar)

          

        elif opcao == "5":
        
            print("Encerrando o sistema...")
            break

        else:
            print("Opção inválida")