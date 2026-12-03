from dp import *
from rich import inspect


def main():
    f1 = Mensalista("Jonathan",8500 )
    f1.calc_sal()
    f1.analisar_sal()

    f2 = Horista("Maria", 25, 250)
    f2.calc_sal()
    f2.analisar_sal()


if __name__ == "__main__":
    main()