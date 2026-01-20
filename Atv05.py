# Sistema de Entrega de Conteúdo Educacional
class Curso:
    def __init__(self, curso):
        self.curso = curso

    def entregar(self):
        pass

class Plataforma(Curso):
    def entregar(self):
        return f"🖥️ Conteúdo do curso {self.curso} liberado na plataforma"
    
class Email(Curso):
    def entregar(self):
        return f"📧 Conteúdo do curso {self.curso} enviado por e-mail"
    
class App(Curso):
    def entregar(self):
        return f"📱 Conteúdo do curso {self.curso} liberado no aplicativo"
    
cursos = [
    Plataforma("Ciências da computação"),
    Email("Artes"),
    App("Letras"),
]

for curso in cursos:
    print(curso.entregar())