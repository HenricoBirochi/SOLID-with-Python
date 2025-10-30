class Animal():
    def comer(self):
        print('O Animal esta comendo')

    def andar(self):
        print('O Animal esta andando')

class Felino(Animal):
    def lamber(self):
        print('O Felino esta lambendo seu pelo')

class Leao(Felino):
    def rugir(self):
        print('O Leao esta rugindo alto')

class Pessoa:
    def observa(self, animal: Animal):
        animal.comer()

renatinho = Pessoa()
animal = Animal()
felino = Felino()
leao = Leao()

# Deve evitar trocar o comportamento de um metodo de uma classe pai na classe filha
# Isso porque a classe filha deve conseguir substituir a classe pai sem que ela mude
# O comportamento da classe pai ou de todo o programa em si
renatinho.observa(animal)
renatinho.observa(felino)
renatinho.observa(leao)