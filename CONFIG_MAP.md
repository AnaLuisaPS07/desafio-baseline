# CONFIG_MAP - Mapa de Itens de Configuração

## 1. Objetivo

Este documento apresenta os Itens de Configuração (ICs) identificados no projeto `desafio-baseline`, bem como suas versões, tipos, status e política de versionamento.

O objetivo é permitir o controle, a rastreabilidade e a organização dos artefatos do projeto ao longo do seu ciclo de vida.

---

## 2. Política de Versionamento

Este projeto utiliza Versionamento Semântico no formato:

```txt
MAJOR.MINOR.PATCH
```

Exemplo:

```txt
1.0.0
```

A política adotada é:

- **MAJOR**: incrementado quando houver mudanças incompatíveis com versões anteriores.
- **MINOR**: incrementado quando forem adicionadas novas funcionalidades compatíveis.
- **PATCH**: incrementado quando forem feitas correções de bugs compatíveis.

A primeira baseline estável do projeto será identificada pela tag:

```txt
v1.0.0
```

---

## 3. Itens de Configuração Identificados

| ID | Item de Configuração | Tipo | Caminho/Referência | Versão | Status | Responsável |
|---|---|---|---|---|---|---|
| IC-001 | Código principal | Código-fonte | `src/main.py` | 1.0.0 | Aprovado | Ana Luísa |
| IC-002 | Classe Tarefa | Código-fonte | `src/tarefa.py` | 1.0.0 | Aprovado | Ana Luísa |
| IC-003 | Gerenciador de Tarefas | Código-fonte | `src/gerenciador_tarefas.py` | 1.0.0 | Aprovado | Ana Luísa |
| IC-004 | README principal | Documentação | `README.md` | 1.0.0 | Aprovado | Ana Luísa |
| IC-005 | Guia de uso | Documentação | `docs/guia_uso.md` | 1.0.0 | Aprovado | Ana Luísa |
| IC-006 | Arquivo de configuração | Configuração | `config/config.env` | 1.0.0 | Aprovado | Ana Luísa |
| IC-007 | Linguagem Python | Tecnologia | Python 3.x | 3.x | Aprovado | Ana Luísa |
| IC-008 | Git | Ferramenta de versionamento | Repositório Git | 1.0.0 | Aprovado | Ana Luísa |
| IC-009 | GitHub | Plataforma de hospedagem | Repositório remoto | 1.0.0 | Aprovado | Ana Luísa |

---

## 4. Baseline Inicial

A baseline inicial do projeto será criada no Git por meio da tag:

```txt
v1.0.0
```

Essa baseline representa a primeira versão estável e aprovada do projeto, contendo:

- código-fonte;
- documentação;
- arquivo de configuração;
- mapa de itens de configuração.

Após criada, essa baseline não deve ser modificada. Caso novas alterações sejam realizadas no projeto, uma nova versão deverá ser criada seguindo a política de versionamento semântico.

---

## 5. Critérios para Criação da Baseline

Antes da criação da baseline `v1.0.0`, foram considerados os seguintes critérios:

- o código executa corretamente;
- os arquivos principais do projeto foram criados;
- a documentação inicial foi registrada;
- o arquivo de configuração foi definido;
- os Itens de Configuração foram identificados;
- o projeto está pronto para ser versionado no Git.

---

## 6. Observação

Este arquivo faz parte da Gerência de Configuração do projeto e deve ser atualizado sempre que novos Itens de Configuração forem adicionados, removidos ou modificados.