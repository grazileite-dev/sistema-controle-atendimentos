
# SISTEMA DE CONTROLE DE ATENDIMENTOS
# Projeto Integrador - Laboratório de Programação

import csv
import os
from collections import deque

ARQUIVO = "atendimentos.csv"

atendimentos = []
fila_pendentes = deque()
proxima_ordem = 1

CAMPOS = [
    "codigo",
    "nome",
    "data",
    "servico",
    "status",
    "ordem_fila"
]


# SALVAR ATENDIMENTOS
def salvar_atendimentos():
    with open(ARQUIVO, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS)
        escritor.writeheader()
        escritor.writerows(atendimentos)


# CARREGAR ATENDIMENTOS
def carregar_atendimentos():
    global proxima_ordem

    if not os.path.exists(ARQUIVO):
        return

    with open(ARQUIVO, "r", newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)

        for linha in leitor:
            linha["codigo"] = int(linha["codigo"])

            if "ordem_fila" not in linha or not linha["ordem_fila"]:
                linha["ordem_fila"] = None
            else:
                linha["ordem_fila"] = int(linha["ordem_fila"])

            atendimentos.append(linha)

    pendentes = [
        item for item in atendimentos
        if item["status"] == "Pendente"
    ]

    pendentes.sort(
        key=lambda item: (
            item["ordem_fila"]
            if item["ordem_fila"] is not None
            else item["codigo"]
        )
    )

    for item in pendentes:
        if item["ordem_fila"] is None:
            item["ordem_fila"] = proxima_ordem

        fila_pendentes.append(item["codigo"])
        proxima_ordem = max(
            proxima_ordem,
            item["ordem_fila"] + 1
        )


# CADASTRAR ATENDIMENTO
def cadastrar_atendimento():
    global proxima_ordem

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
        "status": "Pendente",
        "ordem_fila": proxima_ordem
    }

    proxima_ordem += 1

    atendimentos.append(atendimento)
    fila_pendentes.append(codigo)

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
    global proxima_ordem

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

            if opcao not in status:
                print("Opção inválida.")
                return

            novo_status = status[opcao]

            if novo_status == "Pendente":
                if atendimento["status"] != "Pendente":
                    atendimento["ordem_fila"] = proxima_ordem
                    proxima_ordem += 1
                    fila_pendentes.append(codigo)

            else:
                try:
                    fila_pendentes.remove(codigo)
                except ValueError:
                    pass

                atendimento["ordem_fila"] = None

            atendimento["status"] = novo_status

            salvar_atendimentos()

            print("Status atualizado com sucesso!")
            return

    print("Atendimento não encontrado.")


# CHAMAR PRÓXIMO ATENDIMENTO
def chamar_proximo():
    if not fila_pendentes:
        print("\nNão existem atendimentos pendentes.")
        return

    codigo = fila_pendentes.popleft()

    for atendimento in atendimentos:
        if atendimento["codigo"] == codigo:
            atendimento["status"] = "Em andamento"
            atendimento["ordem_fila"] = None

            salvar_atendimentos()

            print("\nPróximo atendimento chamado!")
            print("Código:", atendimento["codigo"])
            print("Cliente:", atendimento["nome"])
            print("Serviço:", atendimento["servico"])
            print("Status:", atendimento["status"])
            return


# VISUALIZAR FILA FIFO
def visualizar_fila():
    if not fila_pendentes:
        print("\nNão existem atendimentos pendentes.")
        return

    print("\n--- FILA FIFO DE ATENDIMENTOS ---")
    print("Primeiro a entrar será o primeiro a ser chamado.\n")

    for posicao, codigo in enumerate(fila_pendentes, start=1):
        for atendimento in atendimentos:
            if atendimento["codigo"] == codigo:
                print(
                    posicao,
                    "- Código:", atendimento["codigo"],
                    "| Cliente:", atendimento["nome"],
                    "| Serviço:", atendimento["servico"]
                )


# ORDENAR ATENDIMENTOS
def ordenar_atendimentos():
    if not atendimentos:
        print("Nenhum atendimento cadastrado.")
        return

    atendimentos.sort(key=lambda item: item["codigo"])

    print("\nAtendimentos organizados por código.")
    listar_atendimentos()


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
        print("6 - Visualizar fila FIFO")
        print("7 - Chamar próximo atendimento")
        print("8 - Consultar resumo")
        print("9 - Sair")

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
            chamar_proximo()

        elif opcao == "8":
            consultar_resumo()

        elif opcao == "9":
            salvar_atendimentos()
            print("Sistema encerrado.")
            break

        else:
            print("Opção inválida. Tente novamente.")


# INICIAR SISTEMA
carregar_atendimentos()
menu()
