# Sistema de Monitoramento de Saúde
class Monitorar:
    def __init__(self, paciente):
        self.paciente = paciente

    def coletar_dados(self):
        pass

class Watch(Monitorar):
    def coletar_dados(self):
        return f"Coleta de dadoS do paciente {self.paciente} pelo relógio ⌚"
    
class App(Monitorar):
    def coletar_dados(self):
        return f"Coleta de dadoS do paciente {self.paciente} pelo app 📱"

class Clinic(Monitorar):
    def coletar_dados(self):
        return f"Coleta de dadoS do paciente {self.paciente} pela clínica 📋"
    
monitorias = [
    Watch("Tristan"),
    App("Charlie"),
    Clinic("Ana"),
]

for tipos in monitorias:
    print(tipos.coletar_dados())