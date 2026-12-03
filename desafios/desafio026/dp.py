# crie a estrutura capaz de calcular salarios de fucionarios diferentes
#
# funcionario (abc)
# + nome
# + sal_bruto
# + salario
# + sal_min = 1612
# + inss = 7.5
# ------------------
# calc_sal() (abc)
# analisar_sal()

from abc import ABC, abstractmethod

class Funcionario(ABC):

    sal_min = 1612
    inss = 7.5

    def __init__(self, nome = None):
        self.nome = nome
        self.sal_bruto = 0
        self.salario = 0

    @abstractmethod
    def calc_sal(self):
        pass

    def analisar_sal(self):
        print (f"O salário de {self.nome} ({self.__class__.__name__}) é {self.salario} e corresponde a {self.salario / Funcionario.sal_min:.2f} salários mínimos.")


class Horista(Funcionario):
    def __init__(self, nome, valor_hora = 7.37, horas_trab = 220):
        super().__init__(nome)
        self.valor_hora = valor_hora
        self.horas_trab = horas_trab
        self.sal_bruto = self.valor_hora * self.horas_trab

    def calc_sal(self):
        self.salario = self.sal_bruto - (self.sal_bruto * self.inss / 100)
        return f"R${self.salario:.2f}"


class Mensalista(Funcionario):
    def __init__(self, nome, sal_bruto = Funcionario.sal_min):
        super().__init__(nome)
        self.sal_bruto = sal_bruto

    def calc_sal(self):
        self.salario = self.sal_bruto - (self.sal_bruto * self.inss / 100)
