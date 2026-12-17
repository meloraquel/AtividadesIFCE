Sistema de Gerenciamento de Animais em um Petshop
Você deverá desenvolver um sistema para um petshop que cadastre animais e seus tutores, permitindo agendar serviços, consultar dados e visualizar um resumo de atividades.

Requisitos Funcionais
1. Cadastro de Tutor
Nome

CPF (único)

Telefone

2. Cadastro de Animal
Nome

Espécie (Cachorro, Gato, Outro)

Raça

Idade

Tutor (relacionado a um CPF já cadastrado)

Use herança para modelar diferentes tipos de animais (por exemplo, Cachorro, Gato, Outros que herdam de Animal).

3. Serviços
Criar classe Servico com atributos:

Nome (ex: Banho, Tosa, Consulta)

Preço

Animais podem ter serviços agendados.

Crie um método realizar_servico(servico) que registra o serviço feito.

4. Relatórios
Listar todos os animais cadastrados.

Listar os serviços realizados por um animal.

Listar os tutores e seus respectivos animais.


Requisitos Técnicos

Encapsulamento: use atributos privados com métodos getters/setters(@property) quando necessário.

Coleções: use listas ou dicionários para armazenar dados ou arquivos.

Interface: o sistema deve interagir via terminal com input() e print().

Exemplo de uso esperado:
Bem-vindo ao PetShop!


1 - Cadastrar Tutor

2 - Cadastrar Animal

3 - Agendar Serviço

4 - Relatórios

5 - Sair


> 1

Nome do tutor: Ana

CPF: 12345678900

Telefone: (11) 99999-9999


> 2

Nome do animal: Rex

Espécie: cachorro

Raça: Labrador

Idade: 4

CPF do tutor: 12345678900


> 3

Nome do animal: Rex

Serviço: Banho


> 4

--- Serviços realizados por Rex ---

- Banho (R$ 40.0)

Organização esperada do código

2
