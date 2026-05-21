from tarefa import Tarefa

class GerenciadorTarefas:
    def __init__(self):
        self.tarefas = []

    def adicionar_tarefa(self, titulo, descricao):
        tarefa = Tarefa(titulo, descricao)
        if tarefa not in self.tarefas: #evita duplicidade de tarefas
           self.tarefas.append(tarefa)

    def listar_tarefas(self):
        print("\nLISTA DE TAREFAS")

        if not self.tarefas:
            print("Nenhuma tarefa cadastrada.")
            return

        for tarefa in self.tarefas:
            tarefa.exibir()