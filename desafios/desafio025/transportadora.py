# { # crie classes capazes de calcular fretes de veiculos diferentes

    # transporte (abc)
    # -----------------
    # + distancia
    # + frete
    # -----------------
    # +calc_frete(abc)
    #
    # class Moto: # Distancia livre
    #     + fator = 0.50 # multiplicador
    #     calc_frete()
    #
    # class Caminhao: # Minimo 50km distancia
    #     + fator = 1.20 # multiplicador
    #     calc_frete()
    #
    # class Drone: # Maximo 10km distancia
    #     + fator = 9 # multiplicador
    #     calc_frete()
# }

from abc import ABC, abstractmethod



class Transporte(ABC):
    def __init__(self, distancia):
        self.distancia = distancia
        self.frete = 0

    @abstractmethod
    def calc_frete(self):
        pass

class Moto(Transporte):
    fator = 0.50

    def __init__(self, distancia):
        super().__init__(distancia)

    def calc_frete(self):
        self.frete = self.distancia * Moto.fator
        return f"R${self.frete:.2f}"


class Caminhao(Transporte):
    fator = 1.20

    def __init__(self, distancia):
        super().__init__(distancia)

    def calc_frete(self):
        if self.distancia < 50:
            self.frete = 0
            return f"A distância mínima de 50Km."
        else:
            self.frete = self.distancia * Caminhao.fator
            return f"R${self.frete:.2f}"


class Drone(Transporte):
    fator = 9.5

    def __init__(self, distancia):
        super().__init__(distancia)

    def calc_frete(self):
        if self.distancia > 10:
            self.frete = 0
            return f"Distância máxima 10km"
        else:
            self.frete = self.distancia * Drone.fator
            return f"R${self.frete:.2f}"

