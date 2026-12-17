from cadastro import Tutor, Animal, Gato, Cachorro, Servico

tutores = []
animais = []
servicos_disponiveis = [
    Servico("Banho", 40.0),
    Servico("Tosa", 50.0),
    Servico("Consulta", 80.0),
]


def buscar_tutor(cpf):
    cpf_limpo = "".join(c for c in cpf if c.isdigit())
    for tutor in tutores:
        if tutor.cpf == cpf_limpo:
            return tutor
    return None


def buscar_animal(nome):
    for animal in animais:
        if animal.nome.lower() == nome.lower():
            return animal
    return None


def cadastrar_tutor():
    try:
        nome = input("Nome do tutor: ").strip()
        cpf = input("CPF: ").strip()
        telefone = input("Telefone: ").strip()

        if not nome:
            raise ValueError("O nome não pode estar vazio.")
        if not telefone:
            raise ValueError("O telefone não pode estar vazio.")
        cpf_limpo = "".join(c for c in cpf if c.isdigit())
        if len(cpf_limpo) != 11:
            raise ValueError("O CPF deve conter 11 números.")
        if buscar_tutor(cpf_limpo):
            raise ValueError("Já existe um tutor com esse CPF.")

        tutor = Tutor(nome, cpf_limpo, telefone)
        tutores.append(tutor)
        print("Tutor cadastrado com sucesso.")
    except ValueError as erro:
        print(f"Erro: {erro}")


def cadastrar_animal():
    try:
        nome = input("Nome do animal: ").strip()
        especie = input("Espécie (Cachorro, Gato, Outro): ").strip().lower()
        raca = input("Raça: ").strip()
        idade = int(input("Idade: ").strip())
        cpf = input("CPF do tutor: ").strip()

        if not nome:
            raise ValueError("O nome do animal não pode estar vazio.")
        if not raca:
            raise ValueError("A raça não pode estar vazia.")
        if idade < 0:
            raise ValueError("A idade não pode ser negativa.")

        tutor = buscar_tutor(cpf)
        if tutor is None:
            raise ValueError("Não existe tutor cadastrado com esse CPF.")

        if especie == "cachorro":
            animal = Cachorro(nome, raca, idade, tutor)
        elif especie == "gato":
            animal = Gato(nome, raca, idade, tutor)
        elif especie == "outro":
            animal = Animal(nome, "Outro", raca, idade, tutor)
        else:
            raise ValueError("Espécie inválida.")

        animais.append(animal)
        tutor.adicionar_animal(animal)
        print("Animal cadastrado com sucesso.")
    except ValueError as erro:
        print(f"Erro: {erro}")


def agendar_servico():
    try:
        nome_animal = input("Nome do animal: ").strip()
        animal = buscar_animal(nome_animal)
        if animal is None:
            raise ValueError("Animal não encontrado.")

        print("Serviços disponíveis:")
        for i, servico in enumerate(servicos_disponiveis, start=1):
            print(f"{i} - {servico}")

        escolha = int(input("Escolha o serviço: ").strip())
        if escolha < 1 or escolha > len(servicos_disponiveis):
            raise ValueError("Opção de serviço inválida.")

        servico = servicos_disponiveis[escolha - 1]
        animal.realizar_servico(servico)
        print(f"Serviço '{servico.nome}' realizado para {animal.nome}.")
    except ValueError as erro:
        print(f"Erro: {erro}")


def listar_animais():
    if not animais:
        print("Não há animais cadastrados.")
        return

    print("\nAnimais cadastrados:")
    for animal in animais:
        print(animal)


def listar_servicos_por_animal():
    nome = input("Nome do animal: ").strip()
    animal = buscar_animal(nome)
    if animal is None:
        print("Animal não encontrado.")
        return

    print(f"\n--- Serviços realizados por {animal.nome} ---")
    if not animal.servicos:
        print("Nenhum serviço realizado.")
        return

    for servico in animal.servicos:
        print(f"- {servico}")


def listar_tutores_e_animais():
    if not tutores:
        print("Não há tutores cadastrados.")
        return

    print("\nTutores e seus animais:")
    for tutor in tutores:
        print(tutor)
        if tutor.animais:
            for animal in tutor.animais:
                print(f"  - {animal}")
        else:
            print("  - Nenhum animal cadastrado")
        print()


def relatorios():
    print("\n1 - Listar animais")
    print("2 - Serviços realizados por animal")
    print("3 - Tutores e seus animais")
    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        listar_animais()
    elif opcao == "2":
        listar_servicos_por_animal()
    elif opcao == "3":
        listar_tutores_e_animais()
    else:
        print("Opção inválida.")


def main():
    while True:
        print("\nBem-vindo ao PetShop!")
        print("1 - Cadastrar Tutor")
        print("2 - Cadastrar Animal")
        print("3 - Agendar Serviço")
        print("4 - Relatórios")
        print("5 - Sair")

        opcao = input("> ").strip()

        if opcao == "1":
            cadastrar_tutor()
        elif opcao == "2":
            cadastrar_animal()
        elif opcao == "3":
            agendar_servico()
        elif opcao == "4":
            relatorios()
        elif opcao == "5":
            print("Aplicação encerrada.")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()

