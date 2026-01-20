# Sistema de Recomendações de Conteúdo
class Conteudo:
    def __init__(self, title):
        self.title = title
    
    def recomendar(self):
        pass

class Video(Conteudo):
    def recomendar(self):
        return f"assista ao vídeo sobre: {self.title}"
    
class Artigo(Conteudo):
    def recomendar(self):
        return f"Leia o artigo: {self.title}"

class Podcast(Conteudo):
    def recomendar(self):
        return f"Assista/ouça o nosso podcast sobre: {self.title}"
    
conteudo1 = Video("Pornografia e seu mal na sociedade")
print(conteudo1.recomendar())