class Tarefa:
    def __init__(self, titulo, descricao):
        self.titulo = titulo
        self.descricao = descricao
        self.concluida = False

    def concluir(self):
        self.concluida = True

    def exibir(self):
        status = "Concluída" ## simplificação da exibição do status


        print("-" * 40)
        print(f"Título: {self.titulo}")
        print(f"Descrição: {self.descricao}")
        print(f"Status: {status}")