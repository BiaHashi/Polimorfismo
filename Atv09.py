# Sistema de Avaliação de Produtos
class Produto:
    def __init__(self, produto, avaliacao):
        self.produto = produto
        self.avaliacao = avaliacao

    def avaliar(self):
        pass

class Estrelas(Produto):
    def avaliar(self):
        return f"Produto {self.produto} avaliado com {self.avaliacao} estrelas de 10 ⭐"
    
class Comentario(Produto):
    def avaliar(self):
        return f"Produto {self.produto} avaliado com {self.avaliacao} de 10 pelos comentários 💻"
    
class Video_Review(Produto):
    def avaliar(self):
        return f"Produto {self.produto} avaliado com {self.avaliacao} de 10 pelo video review 🎥"
    
produto_1 = Estrelas("Sabão", 5)
produto_2 = Comentario("Máquina de lavar", 3)
produto_3 = Video_Review("Tênnis", 9)

print(produto_1.avaliar())
print(produto_2.avaliar())
print(produto_3.avaliar())