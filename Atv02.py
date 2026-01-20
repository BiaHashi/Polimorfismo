# Sistema de Backup de Arquivos
class Backup:
    def __init__(self, arquivo):
        self.arquivo = arquivo
    
    def fazer_backup(self):
        pass

class Nuvem(Backup):
    def fazer_backup(self):
        return f"Backup do {self.arquivo} salvo na Nuvem"
    
class HD_Externo(Backup):
    def fazer_backup(self):
        return f"Backup do {self.arquivo} salvo no HD Externo"
    
class Servidor_Local(Backup):
    def fazer_backup(self):
        return f"Backup do {self.arquivo} salvo no Servidor Local"
    
backups = [
    Nuvem("dados.zip"),
    HD_Externo("fotos.png"),
    Servidor_Local("relatorio.pdf"),
]
for backup in backups:
    print(backup.fazer_backup())