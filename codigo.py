# Sistema de Controle de Peças Industriais

pecas_aprovadas = []
pecas_reprovadas = []
caixa_atual = []
caixas_fechadas = []

def avaliar_peca(peso, cor, comprimento):
    motivos = []
    if not 95 <= peso <= 105:
        motivos.append("Peso fora do padrão")
    if cor.lower() not in ["azul", "verde"]:
        motivos.append("Cor inválida")
    if not 10 <= comprimento <= 20:
        motivos.append("Comprimento fora do padrão")
    return motivos

def cadastrar_peca():
    print("\n--- Cadastro de Peça ---")
    id_peca = input("ID da peça: ")
    peso = float(input("Peso (g): "))
    cor = input("Cor: ")
    comprimento = float(input("Comprimento (cm): "))

    motivos = avaliar_peca(peso, cor, comprimento)

    if motivos:
        pecas_reprovadas.append({"id": id_peca, "motivos": motivos})
        print("Peça REPROVADA!")
    else:
        pecas_aprovadas.append({"id": id_peca})
        caixa_atual.append(id_peca)
        print("Peça APROVADA!")

        if len(caixa_atual) == 10:
            caixas_fechadas.append(caixa_atual.copy())
            caixa_atual.clear()
            print("Caixa fechada! Iniciando nova caixa.")

def listar_pecas():
    print("\n--- Peças Aprovadas ---")
    for p in pecas_aprovadas:
        print(f"- ID: {p['id']}")

    print("\n--- Peças Reprovadas ---")
    for p in pecas_reprovadas:
        print(f"- ID: {p['id']} | Motivos: {', '.join(p['motivos'])}")

def remover_peca():
    id_remove = input("\nDigite o ID da peça que deseja remover: ")

    for p in pecas_aprovadas:
        if p["id"] == id_remove:
            pecas_aprovadas.remove(p)
            print("Peça removida das aprovadas.")
            return

    for p in pecas_reprovadas:
        if p["id"] == id_remove:
            pecas_reprovadas.remove(p)
            print("Peça removida das reprovadas.")
            return

    print("Peça não encontrada.")

def listar_caixas():
    print("\n--- Caixas Fechadas ---")
    for i, caixa in enumerate(caixas_fechadas, start=1):
        print(f"Caixa {i}: {caixa}")


def gerar_relatorio():
    print("\n===== RELATÓRIO FINAL =====")
    print(f"Peças aprovadas: {len(pecas_aprovadas)}")
    print(f"Peças reprovadas: {len(pecas_reprovadas)}")
    print(f"Caixas utilizadas: {len(caixas_fechadas)}")

def menu():
    while True:
        print("""\n--- MENU ---
1. Cadastrar nova peça
2. Listar peças aprovadas/reprovadas
3. Remover peça cadastrada
4. Listar caixas fechadas
5. Gerar relatório final
6. Sair
""")

        opc = input("Escolha uma opção: ")

        if opc == "1":
            cadastrar_peca()
        elif opc == "2":
            listar_pecas()
        elif opc == "3":
            remover_peca()
        elif opc == "4":
            listar_caixas()
        elif opc == "5":
            gerar_relatorio()
        elif opc == "6":
            print("Encerrando sistema...")
            break
        else:
            print("Opção inválida.")

menu()
