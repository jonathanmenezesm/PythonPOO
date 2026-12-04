# simule o sistema de batalha entre personagens de um rpg
#
# personagem (abc)
# + nome
# + vida
# + golpes
#
# ------------------
# + atacar (alvo, força)
# + receber_dano (dano)
# + curar(abc)
#
# guerreiro
# curar()
#
# mago
# curar()
import random
from abc import ABC, abstractmethod

class Personagem(ABC):
    def __init__(self, nome, vida):
        self.nome = nome
        self.vida = vida
        self.golpes = []


    def atacar(self, alvo, forca = 100):
        if self.vida > 0 and alvo.vida > 0:
            golpe = self.golpes[random.randrange(0, len(self.golpes))]

            print(f"{self.nome}({self.vida}) atacou {alvo.nome}({alvo.vida}) com um golpe {golpe} com a força {forca}.")
            alvo.receber_dano(forca)
        else:
            print(f" O ataque de {self.nome} -> {alvo.nome} não vai acontecer")

    def receber_dano(self, dano):
        fator = random.randint(0, dano)
        self.vida -= fator
        if self.vida < 0:
            self.vida = 0
        print(f"O {self.nome} recebeu dano de {fator}")

    @abstractmethod
    def curar(self):
        pass

class Guerreiro(Personagem):
    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Soco", "Voadora", "Machadada"]

    def curar(self):
        fator = random.randint(0, 100)
        self.vida += fator
        print(f"O {self.nome} enrolou uma atadura nos ferimentos e recuperou {fator} pontos de vida")


class Mago(Personagem):

    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Bola de fogo", "Relâmpago", "Meteoro"]

    def curar(self):
        fator = random.randint(0, 100)
        self.vida += fator
        print(f"O {self.nome} fez uma magia de cura e recuperou {fator} pontos de vida")

