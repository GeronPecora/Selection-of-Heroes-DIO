# Exercício básico para iniciar meus estudos com POO
# Programa para escolha de classes que representa um herói  

class Heroes:
    def __init__(self, name, age, category, weapon):
        self.name = name            # Atributos do herói
        self.age = age
        self.category = category
        self.weapon = weapon

    # Método responsável por exibir as informações do herói escolhido
    def display_data(self):         
        return f"{self.name} - {self.category}"

    # Método que representa o ataque do herói
    def attack(self):
        return f"{self.category} atacou o inimigo com a sua {self.weapon}."

# Lista de heróis
heroes_list = [
    Heroes("Thor", 28, "O Guerreiro", "espada"),
    Heroes("Eldrin", 40, "O Mago", "magia"),
    Heroes("Kael", 32, "O Monge", "artes marciais"),
    Heroes("Ryu", 20, "O Ninja", "shuriken"),
]

# Menu de escolha do herói
print("Escolha o seu herói para combater os inimigos!")
for i, hero in enumerate(heroes_list):
    print(f"{i} - {hero.name}, {hero.category}")


while True:
    choose_hero = input("Escolha o número do seu herói: \n")

    # Verifica se o valor digitado é numérico
    if not choose_hero.isdigit():
        print("Digite apenas números!")
        continue

    choose_hero = int(choose_hero)      # Evita erro ao converter para int

    # Verificação do número na lista e exibe o herói chamado
    if 0 <= choose_hero < len(heroes_list):
        hero = heroes_list[choose_hero]
        print(hero.display_data())
        print("-" * 20)
        print(hero.attack())
        break

    else:
        print("Insira o número correto do herói! Apenas do 0 até o 3.")