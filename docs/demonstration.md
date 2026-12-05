
# Demonstração da Java Development Harness

## 1. Objetivo

Para demonstrar o funcionamento da harness, foi desenvolvida
uma aplicação Java denominada Expense Tracker.

O objetivo da demonstração consiste em validar a utilização
conjunta dos diferentes componentes da harness durante
um processo real de desenvolvimento de software com
um agente de inteligência artificial.

O código da aplicação foi desenvolvido com o apoio
do Claude Code, executado dentro do ambiente Docker
disponibilizado pela harness.

## 2. Descrição da aplicação

Expense Tracker é uma aplicação de gestão de despesas
através de uma interface de linha de comandos.

Cada despesa possui:

- Identificador.
- Descrição.
- Valor monetário.
- Categoria.

A aplicação disponibiliza as seguintes funcionalidades:

- Registo de despesas.
- Listagem de despesas.
- Cálculo do total gasto.
- Filtragem por categoria.
- Remoção de despesas.
- Validação de entradas inválidas.

As despesas são armazenadas em memória, não sendo
utilizada uma base de dados ou persistência em ficheiros.

## 3. Criação do projeto

O projeto foi criado através do seguinte comando:

```bash
python scripts/create_project.py expense-tracker
```

A harness gerou automaticamente:

- Estrutura Java.
- Configuração Maven.
- Configuração JUnit.
- Configuração Checkstyle.
- Configurações Docker.
- Configurações do Claude Code.
- Repositório Git independente.
- Commit inicial.
- Workflow de integração contínua.

Posteriormente, foi criado um repositório remoto
independente no GitHub.

## 4. Inicialização do agente

O agente foi iniciado através do comando:

```bash
python scripts/run_agent.py expense-tracker
```

O Claude Code foi executado dentro de um contentor Docker,
com o projeto disponibilizado no diretório /workspace.

O agente utilizou as configurações de permissões
e as instruções fornecidas pela harness.

## 5. Processo de desenvolvimento

A aplicação foi desenvolvida incrementalmente,
através de funcionalidades independentes.

Para cada funcionalidade foi utilizado o seguinte processo:

1. Criação de uma branch.
2. Definição dos requisitos pelo utilizador.
3. Elaboração de um plano pelo agente.
4. Revisão e aprovação humana.
5. Implementação do código pelo agente.
6. Criação de testes automatizados.
7. Validação através do Maven.
8. Revisão do código.
9. Commit e push pelo utilizador.
10. Validação através do GitHub Actions.
11. Pull request e merge.

## 6. Arquitetura da aplicação

A aplicação é constituída por quatro classes principais.

### Expense

Representa uma despesa individual.

É responsável por armazenar os atributos da despesa
e validar os valores recebidos.

### ExpenseManager

É responsável pela lógica de negócio da aplicação.

Permite registar, listar, remover e filtrar despesas,
bem como calcular o total gasto.

### ExpenseTrackerCLI

É responsável pela interação com o utilizador.

Apresenta o menu, recebe os dados introduzidos,
trata entradas inválidas e apresenta os resultados.

### App

Representa o ponto de entrada da aplicação.

Inicializa os componentes necessários e executa
a interface de linha de comandos.

```mermaid
flowchart TD
    U[Utilizador] --> A[App]
    A --> C[ExpenseTrackerCLI]
    C --> M[ExpenseManager]
    M --> E[Expense]
```

## 7. Evolução do desenvolvimento

| Etapa | Branch | Total de testes JUnit |
|---|---|---:|
| Projeto inicial | main | 1 |
| Modelo de despesa | feat/expense-model | 23 |
| Registo e listagem | feat/expense-manager | 46 |
| Cálculo do total | feat/expense-total | 52 |
| Filtragem por categoria | feat/expense-category | 71 |
| Remoção de despesas | feat/expense-removal | 85 |
| Interface CLI | feat/expense-cli | 159 |

Os valores apresentados correspondem aos resultados
reportados durante as validações de cada etapa,
incluindo as execuções dos testes parametrizados.

## 8. Correção de erros pelo agente

Durante a implementação da interface CLI foram identificados
dois problemas através das ferramentas de validação:

- Um erro de compilação relacionado com a utilização
  de return numa estrutura switch.
- Uma falha num teste parametrizado relacionada com
  a interpretação de uma vírgula como separador
  de colunas pelo CsvSource.

O agente analisou os resultados das validações,
corrigiu os problemas e voltou a executar os testes.

Este processo demonstrou a utilização do feedback
das ferramentas de desenvolvimento para orientar
a correção do código.

## 9. Validação automatizada

A aplicação foi validada através do comando:

```bash
mvn clean test
```

Resultados finais reportados:

- 159 testes JUnit executados.
- 0 falhas.
- 0 erros.
- 0 violações de Checkstyle.
- Compilação concluída com sucesso.

Distribuição dos testes:

| Classe de testes | Testes executados |
|---|---:|
| AppTest | 1 |
| ExpenseTest | 22 |
| ExpenseManagerTest | 62 |
| ExpenseTrackerCLITest | 74 |
| Total | 159 |

A integração contínua do projeto também executou
as validações através dos jobs test-java e test-docker.

## 10. Validação manual

A aplicação foi executada manualmente após a conclusão
do desenvolvimento.

Foram verificadas as funcionalidades de registo,
listagem, cálculo do total, filtragem por categoria,
remoção de despesas e tratamento de entradas inválidas.

Exemplo de dados utilizados para demonstrar a aplicação:

| ID | Descrição | Valor | Categoria |
|---:|---|---:|---|
| 1 | Supermercado | 45,90 | Alimentação |
| 2 | Autocarro | 12,50 | Transporte |
| 3 | Restaurante | 20,00 | Alimentação |

O total das despesas é 78,40.

Após a remoção da despesa com identificador 2,
o total passa a ser 65,90.

## 11. Resultados da demonstração

A demonstração permitiu validar:

- A geração automática de projetos.
- A utilização do agente dentro da sandbox Docker.
- A aplicação das configurações de permissões.
- O desenvolvimento incremental com supervisão humana.
- A compilação e execução de testes automatizados.
- A análise estática de código.
- O controlo de versões independente.
- A utilização de branches e pull requests.
- A integração contínua da aplicação.
- A execução manual do software produzido.

## 12. Repositório da aplicação

A aplicação encontra-se num repositório independente:

https://github.com/AlexandreChimello/expense-tracker

O acesso ao repositório depende das permissões
atribuídas pelo seu proprietário.

## 13. Conclusão

O desenvolvimento do Expense Tracker demonstrou
a capacidade da Java Development Harness de suportar
um processo completo de desenvolvimento incremental
de uma pequena aplicação Java com um agente de IA.

A harness permitiu automatizar a preparação do projeto,
disponibilizar um ambiente isolado, integrar ferramentas
de validação e manter a rastreabilidade das alterações.

O utilizador manteve a responsabilidade pela aprovação,
revisão e integração do código produzido.
