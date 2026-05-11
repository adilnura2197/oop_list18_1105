class Gul:
    def __init__(self, nom):
        self.nom = nom


class Bog:
    def __init__(self):
        self.gullar = []

    def add_flower(self, flower):
        self.gullar.append(flower.nom)

    def info(self):
        print(self.gullar)


g1 = Gul("Atirgul")
g2 = Gul("Lola")

b1 = Bog()
b1.add_flower(g1)
b1.add_flower(g2)
b1.info()
