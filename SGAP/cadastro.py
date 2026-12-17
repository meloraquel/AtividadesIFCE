class Tutor:
    def __init__(self, nome, cpf, telefone):
        self.nome = nome
        self.cpf = cpf
        self.telefone = telefone
        self._animais = []

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, novo_nome):
        if not novo_nome.strip():
            raise ValueError("O nome não pode estar vazio.")
        self._nome = novo_nome.strip()

    @property
    def cpf(self):
        return self._cpf

    @cpf.setter
    def cpf(self, novo_cpf):
        cpf_limpo = "".join(c for c in novo_cpf if c.isdigit())
        if len(cpf_limpo) != 11:
            raise ValueError("O CPF deve conter 11 números.")
        self._cpf = cpf_limpo

    @property
    def telefone(self):
        return self._telefone

    @telefone.setter
    def telefone(self, novo_telefone):
        if not novo_telefone.strip():
            raise ValueError("O telefone não pode estar vazio.")
        self._telefone = novo_telefone.strip()

    @property
    def animais(self):
        return self._animais

    def adicionar_animal(self, animal):
        self._animais.append(animal)

    def __str__(self):
        return f"Nome: {self.nome}\nCPF: {self.cpf}\nTelefone: {self.telefone}"


class Servico:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, novo_nome):
        if not novo_nome.strip():
            raise ValueError("O nome do serviço não pode estar vazio.")
        self._nome = novo_nome.strip()

    @property
    def preco(self):
        return self._preco

    @preco.setter
    def preco(self, novo_preco):
        if novo_preco < 0:
            raise ValueError("O preço não pode ser negativo.")
        self._preco = novo_preco

    def __str__(self):
        return f"{self.nome} (R$ {self.preco:.2f})"


class Animal:
    def __init__(self, nome, especie, raca, idade, tutor):
        self.nome = nome
        self._especie = especie
        self._raca = raca
        self.idade = idade
        self._tutor = tutor
        self._servicos = []

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, novo_nome):
        if not novo_nome.strip():
            raise ValueError("O nome do animal não pode estar vazio.")
        self._nome = novo_nome.strip()

    @property
    def especie(self):
        return self._especie

    @property
    def raca(self):
        return self._raca

    @property
    def idade(self):
        return self._idade

    @idade.setter
    def idade(self, nova_idade):
        if nova_idade < 0:
            raise ValueError("A idade não pode ser negativa.")
        self._idade = nova_idade

    @property
    def tutor(self):
        return self._tutor

    @property
    def servicos(self):
        return self._servicos

    def realizar_servico(self, servico):
        if not isinstance(servico, Servico):
            raise ValueError("O serviço informado é inválido.")
        self._servicos.append(servico)


    def __str__(self):
        return f"{self.nome} - {self.especie} - Raça: {self.raca} - Idade: {self.idade}"


class Cachorro(Animal):
    def __init__(self, nome, raca, idade, tutor):
        super().__init__(nome, "Cachorro", raca, idade, tutor)




class Gato(Animal):
    def __init__(self, nome, raca, idade, tutor):
        super().__init__(nome, "Gato", raca, idade, tutor)

