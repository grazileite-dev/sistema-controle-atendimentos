
# SISTEMA DE CONTROLE DE ATENDIMENTOS
# Projeto Integrador - Laboratório de Programação

import csv

ARQUIVO = "atendimentos.csv"

atendimentos = []


# SALVAR ATENDIMENTOS
def salvar_atendimentos():
    campos = ["codigo", "nome", "data", "servico", "status"]

    with open(ARQUIVO, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(atendimentos)


# CARREGAR ATENDIMENTOS
def carregar_atendimentos():
    try:
        with open(ARQUIVO, "r", newline="", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)

            for linha in leitor:
                linha["codigo"] = int(linha["codigo"])
                atendimentos.append(linha)

    except FileNotFoundError:
        pass


# CADASTRAR ATENDIMENTO
def cadastrar_atendimento():
    print("\n--- NOVO ATENDIMENTO ---")

    nome = input("Nome do cliente: ").strip()
    while not nome:
        print("O nome não pode ficar vazio.")
        nome = input("Nome do cliente: ").strip()

    data = input("Data do atendimento: ").strip()
    while not data:
        print("A data não pode ficar vazia.")
        data = input("Data do atendimento: ").strip()

    servico = input("Serviço solicitado: ").strip()
    while not servico:
        print("O serviço não pode ficar vazio.")
        servico = input("Serviço solicitado: ").strip()

    if atendimentos:
        codigo = max(item["codigo"] for item in atendimentos) + 1
    else:
        codigo = 1

    atendimento = {
        "codigo": codigo,
        "nome": nome,
        "data": data,
        "servico": servico,
        "status": "Pendente"
    }

    atendimentos.append(atendimento)
    salvar_atendimentos()

    print("\nAtendimento cadastrado com sucesso!")
    print("Código:", codigo)


# LISTAR ATENDIMENTOS
def listar_atendimentos():
    if not atendimentos:
        print("\nNenhum atendimento cadastrado.")
        return

    print("\n--- LISTA DE ATENDIMENTOS ---")

    for atendimento in atendimentos:
        print("\nCódigo:", atendimento["codigo"])
        print("Cliente:", atendimento["nome"])
        print("Data:", atendimento["data"])
        print("Serviço:", atendimento["servico"])
        print("Status:", atendimento["status"])


# BUSCAR ATENDIMENTO
def buscar_atendimento():
    try:
        codigo = int(input("Digite o código do atendimento: "))
    except ValueError:
        print("Digite um código numérico válido.")
        return

    for atendimento in atendimentos:
        if atendimento["codigo"] == codigo:
            print("\n--- ATENDIMENTO ENCONTRADO ---")
            print("Código:", atendimento["codigo"])
            print("Cliente:", atendimento["nome"])
            print("Data:", atendimento["data"])
            print("Serviço:", atendimento["servico"])
            print("Status:", atendimento["status"])
            return

    print("Atendimento não encontrado.")


# ATUALIZAR STATUS
def atualizar_status():
    try:
        codigo = int(input("Código do atendimento: "))
    except ValueError:
        print("Digite um código numérico válido.")
        return

    for atendimento in atendimentos:
        if atendimento["codigo"] == codigo:
            print("\n1 - Pendente")
            print("2 - Em andamento")
            print("3 - Concluído")

            opcao = input("Novo status: ")

            status = {
                "1": "Pendente",
                "2": "Em andamento",
                "3": "Concluído"
            }

            if opcao in status:
                atendimento["status"] = status[opcao]
                salvar_atendimentos()
                print("Status atualizado com sucesso!")
            else:
                print("Opção inválida.")

            return

    print("Atendimento não encontrado.")


# ORDENAR ATENDIMENTOS
def ordenar_atendimentos():
    if not atendimentos:
        print("Nenhum atendimento cadastrado.")
        return

    atendimentos.sort(key=lambda item: item["codigo"])

    print("\nAtendimentos organizados por código.")
    listar_atendimentos()


# VISUALIZAR FILA DE PENDENTES
def visualizar_fila():
    pendentes = [
        atendimento for atendimento in atendimentos
        if atendimento["status"] == "Pendente"
    ]

    if not pendentes:
        print("\nNão existem atendimentos pendentes.")
        return

    print("\n--- FILA DE ATENDIMENTOS PENDENTES ---")

    for atendimento in pendentes:
        print(
            "Código:", atendimento["codigo"],
            "| Cliente:", atendimento["nome"],
            "| Serviço:", atendimento["servico"]
        )


# RESUMO DOS ATENDIMENTOS
def consultar_resumo():
    total = len(atendimentos)

    pendentes = sum(
        1 for item in atendimentos
        if item["status"] == "Pendente"
    )

    andamento = sum(
        1 for item in atendimentos
        if item["status"] == "Em andamento"
    )

    concluidos = sum(
        1 for item in atendimentos
        if item["status"] == "Concluído"
    )

    print("\n--- RESUMO DOS ATENDIMENTOS ---")
    print("Total de atendimentos:", total)
    print("Pendentes:", pendentes)
    print("Em andamento:", andamento)
    print("Concluídos:", concluidos)


# MENU PRINCIPAL
def menu():
    while True:
        print("\n===================================")
        print(" SISTEMA DE CONTROLE DE ATENDIMENTOS")
        print("===================================")
        print("1 - Cadastrar atendimento")
        print("2 - Listar atendimentos")
        print("3 - Buscar atendimento")
        print("4 - Atualizar status")
        print("5 - Ordenar por código")
        print("6 - Visualizar fila de pendentes")
        print("7 - Consultar resumo")
        print("8 - Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            cadastrar_atendimento()

        elif opcao == "2":
            listar_atendimentos()

        elif opcao == "3":
            buscar_atendimento()

        elif opcao == "4":
            atualizar_status()

        elif opcao == "5":
            ordenar_atendimentos()

        elif opcao == "6":
            visualizar_fila()

        elif opcao == "7":
            consultar_resumo()

        elif opcao == "8":
            salvar_atendimentos()
            print("Sistema encerrado.")
            break

        else:
            print("Opção inválida. Tente novamente.")


# INICIAR SISTEMA
carregar_atendimentos()
menu()
