
pacientes = []


def cadastrar_paciente():
    try:
        nome = input("Nome do paciente: ").strip()
        idade = int(input("Idade: ").strip())
        telefone = input("Telefone: ").strip()
        paciente = {"nome": nome, "idade": idade, "telefone": telefone}
        pacientes.append(paciente)
        print("\n Paciente cadastrado com sucesso!\n")
    except ValueError:
        print("\n Idade inválida. Digite apenas números.\n")


def ver_estatisticas():
    if not pacientes:
        print("\n Nenhum paciente cadastrado ainda.\n")
        return
    total = len(pacientes)
    idades = [p["idade"] for p in pacientes]
    media = sum(idades) / total
    mais_novo = min(pacientes, key=lambda p: p["idade"])
    mais_velho = max(pacientes, key=lambda p: p["idade"])
    print("\n=== ESTATÍSTICAS ===")
    print(f"Total de pacientes: {total}")
    print(f"Idade média: {media:.1f} anos")
    print(f"Paciente mais novo: {mais_novo['nome']} ({mais_novo['idade']} anos)")
    print(f"Paciente mais velho: {mais_velho['nome']} ({mais_velho['idade']} anos)\n")


def buscar_paciente():
    nome_busca = input("Digite o nome do paciente para buscar: ").strip().lower()
    encontrados = [p for p in pacientes if nome_busca in p["nome"].lower()]
    if encontrados:
        print("\n=== PACIENTES ENCONTRADOS ===")
        for p in encontrados:
            print(f"Nome: {p['nome']} | Idade: {p['idade']} | Telefone: {p['telefone']}")
        print()
    else:
        print("\n Nenhum paciente encontrado com esse nome.\n")


def listar_pacientes():
    if not pacientes:
        print("\n Nenhum paciente cadastrado ainda.\n")
        return
    print("\n=== LISTA DE PACIENTES ===")
    for i, p in enumerate(pacientes, start=1):
        print(f"{i}. {p['nome']} | Idade: {p['idade']} | Telefone: {p['telefone']}")
    print()


def menu():
    while True:
        print("=== SISTEMA CLÍNICA VIDA+ ===")
        print("1. Cadastrar paciente")
        print("2. Ver estatísticas")
        print("3. Buscar paciente")
        print("4. Listar todos os pacientes")
        print("5. Sair")

        opcao = input("Escolha uma opção: ").strip()
        if opcao == "1":
            cadastrar_paciente()
        elif opcao == "2":
            ver_estatisticas()
        elif opcao == "3":
            buscar_paciente()
        elif opcao == "4":
            listar_pacientes()
        elif opcao == "5":
            print("\nEncerrando o sistema... Até mais!")
            break
        else:
            print("\n Opção inválida. Tente novamente.\n")


menu()
