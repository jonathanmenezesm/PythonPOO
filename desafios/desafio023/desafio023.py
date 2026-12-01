# implemente o seguinte diagrama de classes
# ------------------------|
# Poligono (abstract)     |
# ------------------------|
# qtd_lados               |
# ------------------------|
# perimetro() (abstract)  |
# area() (abstract)       |

# ------------------------|
# Quadrado                |
# ------------------------|
# lados                   |
# ------------------------|
# perimetro() (abstract)  |
# area() (abstract)       |

# ------------------------|
# Circulo                 |
# ------------------------|
# raio                    |
# ------------------------|
# perimetro()             |
# area()                  |

from abc import ABC, abstractmethod


class Poligonos(ABC):
    def __init__(self, qtd_lados):
        self.qtd_lados = qtd_lados

    @abstractmethod
    def perimetro(self):
        pass

    @abstractmethod
    def area(self):
        pass


class Quadrado(Poligonos):
    def __init__(self, lado):
        super().__init__(4)
        self.lado = lado

    def perimetro(self):
        return 4 * self.lado

    def area(self):
        return self.lado ** 2


class Circulo:
    def __init__(self, raio):
        self.raio = raio

    def perimetro(self, pi=3.14):
        return 2 * pi * self.raio

    def area(self, pi=3.14):
        return pi * (self.raio ** 2)


# ----------------------------------------------

q = Quadrado(5)
print(f"Perímetro do quadrado: {q.perimetro()}")
print(f"Área do quadrado: {q.area()}")

c = Circulo(12)
print(f"Perímetro do círculo: {c.perimetro():.2f}")
print(f"Área do círculo: {c.area():.2f}")
c = Circulo(12)

q = Quadrado(12)

print(f"Perímetro do quadrado: {q.perimetro()}")
print(f"Área do quadrado: {q.area()}")
print(f"Perímetro: {c.perimetro():.1f}")
print(f"Área: {c.area():.2f}")
