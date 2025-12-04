import xmlrpc.client

s = xmlrpc.client.ServerProxy("http://localhost:9000")

while True:
    print("\n=== MENU ===")
    print("1 - Adicionar contato")
    print("2 - Listar contatos")
    print("3 - Atualizar contato")
    print("4 - Excluir contato")
    print("0 - Sair")
    opc = input("Escolha: ")

    if opc == "1":
        nome = input("Nome: ")
        tel = input("Telefone: ")
        print(s.adicionar(nome, tel))

    elif opc == "2":
        contatos = s.listar()
        print("\n--- Lista de Contatos ---")
        for i, c in enumerate(contatos):
            print(f"{i} - {c['nome']} ({c['telefone']})")

    elif opc == "3":
        indice = int(input("Índice do contato: "))
        nome = input("Novo nome: ")
        tel = input("Novo telefone: ")
        print(s.atualizar(indice, nome, tel))

    elif opc == "4":
        indice = int(input("Índice do contato: "))
        print(s.excluir(indice))

    elif opc == "0":
        break

    else:
        print("Opção inválida.")