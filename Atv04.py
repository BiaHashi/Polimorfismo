# Sistema de Cálculo de Impostos
class Imposto:
    def calcular_impostos(self, valor):
        pass

class Pessoa_Fisica(Imposto):
    def calcular_imposto(self, valor):
        return valor * 0.15
    
class MEI(Imposto):
    def calcular_imposto(self, valor):
        return 60
    
class Empresa(Imposto):
    def calcular_imposto(self, valor):
        return valor * 0.25

pf = Pessoa_Fisica()
mei = MEI()
empresa = Empresa()

print(pf.calcular_imposto(1000))
print(mei.calcular_imposto(1000))
print(empresa.calcular_imposto(1000))