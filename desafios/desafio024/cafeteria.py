# Simule uma cafeteira orientada a objetos:
# classe BebidaQuente (abstract)
# + preparar()
# + ferver_agua()
# + misturar () (abstract)
# + servir() () (abstract)

from abc import ABC, abstractmethod


class BebidaQuente(ABC):
    def preparar(self):
        print("---- Iniciando o preparo ----")
        self.ferver_agua()
        self.misturar()
        self.servir()
        print("---- Bebida pronta! ----\n")


    def ferver_agua(self):
        print("1. Fervendo a água a 100º Celcius.")

    @abstractmethod
    def misturar(self):
        pass

    @abstractmethod
    def servir(self):
        pass

class Cafe(BebidaQuente):

    def misturar(self):
        print("2. Passando a água pressurizada pelo pó de café!")

    def servir(self):
        print("3. Servindo em xícara de café.")


class Cha(BebidaQuente):

    def misturar(self):
        print("2. Mergulhando o sachê de chá na água")

    def servir(self):
        print("3. Retirando o sachê de chá da água")


class Leite(BebidaQuente):

    def misturar(self):
        print("2. Misturando o leite em pó na água quente")

    def servir(self):
        print("3. Leite sendo despejado na caneca com café")


