# Sistema de Moderação de Conteúdo
class Moderacao:
    def __init__(self, conteudo):
        self.conteudo = conteudo

    def moderar(self):
        pass

class Filtro_Automatico(Moderacao):
    def moderar(self):
        return f"🤖 Conteúdo {self.conteudo} filtrado automaticamente"
    
class Moderador_Humano(Moderacao):
    def moderar(self):
        return f"👤 Conteúdo {self.conteudo} revisado por humano"
    
class IA(Moderacao):
    def moderar(self):
        return f"🧠 Conteúdo {self.conteudo} revisado por IA"

cont_1 = Filtro_Automatico("React")
cont_2 = Moderador_Humano("Terror")
cont_3 = IA("Quiz")

print(cont_1.moderar())
print(cont_2.moderar())
print(cont_3.moderar())