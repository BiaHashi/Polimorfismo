# Sistema de Experiência do Usuário (UX)
class Ususario:
    def __init__(self, usuario, feedback):
        self.usuario = usuario
        self.feedback = feedback

    def coletar_feedback(self):
        pass

class Pesquisa(Ususario):
    def coletar_feedback(self):
        return f"Usuário {self.usuario} recebeu um feedback: {self.feedback}"
    
class Teste_AB(Ususario):
    def coletar_feedback(self):
        return f"Usuário {self.usuario} recebeu um feedback: {self.feedback}"
    
class Entrevista(Ususario):
    def coletar_feedback(self):
        return f"Usuário {self.usuario} recebeu um feedback: {self.feedback}"