
# Exemplos de utilização

Este diretório apresenta aplicações desenvolvidas
através da Java Development Harness.

## Expense Tracker

Expense Tracker é uma aplicação Java de gestão de despesas
através de uma interface de linha de comandos.

A aplicação foi desenvolvida com o apoio do Claude Code,
executado dentro da sandbox Docker disponibilizada
pela harness.

### Funcionalidades

- Registar despesas.
- Listar despesas.
- Consultar o total gasto.
- Filtrar despesas por categoria.
- Remover despesas.
- Validar entradas inválidas.

### Tecnologias utilizadas

- Java 25.
- Maven.
- JUnit 5.
- Checkstyle.
- Docker.
- Claude Code.
- Git e GitHub Actions.

### Repositório

O código-fonte da aplicação encontra-se disponível em:

https://github.com/AlexandreChimello/expense-tracker

É necessário possuir autorização de acesso ao repositório.

### Executar a aplicação

Clonar o repositório:

```bash
git clone https://github.com/AlexandreChimello/expense-tracker.git
cd expense-tracker
```

Com Java 25 e Maven instalados, executar:

```bash
mvn clean test
java -cp target/classes com.example.App
```

### Validar através do Docker

A partir da raiz do repositório da aplicação:

```bash
docker build -t expense-tracker-test .
docker run --rm expense-tracker-test
```

Estes comandos executam a validação automatizada
da aplicação dentro de um contentor Docker.

### Interface da aplicação

```text
========== EXPENSE TRACKER ==========

1. Registar despesa
2. Listar despesas
3. Consultar total gasto
4. Consultar despesas por categoria
5. Remover despesa
0. Sair
```

### Resultados

Na validação final foram reportados:

- 159 testes JUnit aprovados.
- 0 falhas nos testes.
- 0 erros de compilação.
- 0 violações de Checkstyle.

A aplicação também foi validada manualmente.

### Documentação adicional

O processo de desenvolvimento encontra-se documentado
em [Demonstração da Harness](../docs/demonstration.md).
