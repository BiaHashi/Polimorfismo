# Sistema de Geração de Certificados
class Certificado:
    def __init__(self, aluno):
        self.aluno = aluno
    
    def gerar_certificado(self):
        pass

class Simples(Certificado):
    def gerar_certificado(self):
        return f"📜 Certificado simples emitido para o(a) aluno(a) {self.aluno}"
    
class Personalizado(Certificado):
    def gerar_certificado(self):
        return f"📜 Certificado personalizado emitido para o(a) aluno(a) {self.aluno}"
    
class Premium(Certificado):
    def gerar_certificado(self):
        return f"📜 Certificado premium emitido para o(a) aluno(a) {self.aluno}"
    
alunos = [
    Simples("Cherry"),
    Personalizado("Caio"),
    Premium("Bia"),
]
for aluno in alunos:
    print(aluno.gerar_certificado())