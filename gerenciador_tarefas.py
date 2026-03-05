def adicionar_tarefa(tarefas, nome_tarefa):
    tarefa = {"tarefa": nome_tarefa, "completada": False}
    tarefas.append(tarefa)
    print(f"Tarefa '{nome_tarefa}' adicionada com sucesso!")


def ver_tarefas(tarefas):
    if len(tarefas) == 0:
        print("\nNenhuma tarefa cadastrada.")
        return

    print("\nLista de Tarefas:")
    for indice, tarefa in enumerate(tarefas, start=1):
        status = "✓" if tarefa["completada"] else " "
        print(f"{indice}. [{status}] {tarefa['tarefa']}")


def atualizar_tarefa(tarefas, indice_tarefa, novo_nome_tarefa):
    try:
        indice = int(indice_tarefa) - 1
    except ValueError:
        print("Digite um número válido.")
        return

    if 0 <= indice < len(tarefas):
        nome_antigo = tarefas[indice]["tarefa"]
        tarefas[indice]["tarefa"] = novo_nome_tarefa
        print(f"Tarefa {indice_tarefa} atualizada: '{nome_antigo}' → '{novo_nome_tarefa}'")
    else:
        print("Índice de tarefa inválido.")


def completar_tarefa(tarefas, indice_tarefa):
    try:
        indice = int(indice_tarefa) - 1
    except ValueError:
        print("Digite um número válido.")
        return

    if 0 <= indice < len(tarefas):
        tarefas[indice]["completada"] = True
        print(f"Tarefa {indice_tarefa} marcada como completada ✓")
    else:
        print("Índice de tarefa inválido.")


def deletar_tarefas_completadas(tarefas):
    antes = len(tarefas)
    tarefas[:] = [t for t in tarefas if not t["completada"]]
    removidas = antes - len(tarefas)

    if removidas == 0:
        print("Nenhuma tarefa completada para deletar.")
    else:
        print(f"{removidas} tarefa(s) completada(s) removida(s) com sucesso!")


def main():
    tarefas = []

    while True:
        print("\nMenu do Gerenciador de Lista de Tarefas")
        print("1. Adicionar tarefa")
        print("2. Ver tarefas")
        print("3. Atualizar tarefa")
        print("4. Completar tarefa")
        print("5. Deletar tarefas completadas")
        print("6. Sair")

        escolha_user = input("Digite a sua escolha: ").strip()

        if escolha_user == "1":
            nome_tarefa = input("Digite o nome da tarefa que deseja adicionar: ").strip()
            if nome_tarefa:
                adicionar_tarefa(tarefas, nome_tarefa)
            else:
                print("Nome da tarefa não pode ser vazio.")

        elif escolha_user == "2":
            ver_tarefas(tarefas)

        elif escolha_user == "3":
            ver_tarefas(tarefas)
            indice_tarefa = input("Digite o número da tarefa que deseja atualizar: ").strip()
            novo_nome = input("Digite o novo nome da tarefa: ").strip()
            if novo_nome:
                atualizar_tarefa(tarefas, indice_tarefa, novo_nome)
            else:
                print("Novo nome não pode ser vazio.")

        elif escolha_user == "4":
            ver_tarefas(tarefas)
            indice_tarefa = input("Digite o número da tarefa que deseja completar: ").strip()
            completar_tarefa(tarefas, indice_tarefa)

        elif escolha_user == "5":
            deletar_tarefas_completadas(tarefas)
            ver_tarefas(tarefas)

        elif escolha_user == "6":
            print("Programa Finalizado.")
            break

        else:
            print("Opção inválida. Digite um número de 1 a 6.")


if __name__ == "__main__":
    main()