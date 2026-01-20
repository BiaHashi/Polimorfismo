# Sistema de Agendamento de Aulas
class Aula:
    def __init__(self, tema):
        self.tema = tema

    def agendar(self):
        pass

class Ao_Vivo(Aula):
    def agendar(self):
        return f"Aula ao vivo sobre {self.tema}"
    
class Gravadas(Aula):
    def agendar(self):
        return f"Aulas gravadas sobre {self.tema}"
    
class Mentoria(Aula):
    def agendar(self):
        return f"Mentoria sobre {self.tema}"
    
aulas = [
    Ao_Vivo('Português'),
    Gravadas('Matemática'),
    Mentoria('Ciências'),
]
for aula in aulas:
    print(aula.agendar())