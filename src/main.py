from gerenciador_tarefas import GerenciadorTarefas

def main():
    sistema = GerenciadorTarefas()

    sistema.adicionar_tarefa(
        "Criar baseline",
        "Criar a tag v1.0.0 no Git"
    )

    sistema.adicionar_tarefa(
        "Documentar ICs",
        "Criar o arquivo CONFIG_MAP.md"
    )

    sistema.listar_tarefas()

if __name__ == "__main__":
    main()