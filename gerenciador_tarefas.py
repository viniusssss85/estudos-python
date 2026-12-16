import json

ARQUIVO = "tarefas.json"


def carregar():
    try:
        with open(ARQUIVO, "r") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []


def salvar(tarefas):
    with open(ARQUIVO, "w") as arquivo:
        json.dump(tarefas, arquivo, indent=2)


def listar(tarefas):
    if len(tarefas) == 0:
        print("Nenhuma tarefa cadastrada.")
        return
    for numero, tarefa in enumerate(tarefas, start=1):
        if tarefa["concluida"]:
            marca = "[x]"
        else:
            marca = "[ ]"
        print(f"{numero} - {marca} {tarefa['titulo']}")


def pedir_numero(tarefas):
    try:
        numero = int(input("Numero da tarefa: "))
    except ValueError:
        print("Digite apenas numeros.")
        return None
    if numero < 1 or numero > len(tarefas):
        print("Esse numero nao existe na lista.")
        return None
    return numero - 1


tarefas = carregar()

while True:
    print("\n=== GERENCIADOR DE TAREFAS ===")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Concluir tarefa")
    print("4 - Excluir tarefa")
    print("0 - Sair")

    try:
        opcao = int(input("Escolha uma opcao: "))
    except ValueError:
        print("Digite apenas numeros.")
        continue

    if opcao == 0:
        print("Ate logo!")
        break
    elif opcao == 1:
        titulo = input("Titulo da tarefa: ").strip()
        if titulo == "":
            print("O titulo nao pode ficar vazio.")
        else:
            tarefas.append({"titulo": titulo, "concluida": False})
            salvar(tarefas)
            print("Tarefa adicionada!")
    elif opcao == 2:
        listar(tarefas)
    elif opcao == 3:
        listar(tarefas)
        indice = pedir_numero(tarefas)
        if indice is not None:
            tarefas[indice]["concluida"] = True
            salvar(tarefas)
            print("Tarefa concluida!")
    elif opcao == 4:
        listar(tarefas)
        indice = pedir_numero(tarefas)
        if indice is not None:
            removida = tarefas.pop(indice)
            salvar(tarefas)
            print(f"Tarefa removida: {removida['titulo']}")
    else:
        print("Opcao invalida.")