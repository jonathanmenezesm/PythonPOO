from rich import inspect

from programa import *


def main():
    p1 = Guerreiro("John", 1000)
    p2 = Mago("Brunk", 2000)

    p1.atacar(p2, 200)
    p2.atacar(p1, 500)
    p1.curar()
    p2.curar()

if __name__ == "__main__":
    main()