
# Java Development Harness

## Sobre o projeto

A Java Development Harness é uma ferramenta criada para
automatizar a configuração e a validação de pequenos
projetos Java.

O objetivo é fornecer um ambiente de desenvolvimento
padronizado, reproduzível e preparado para trabalhar
com agentes de inteligência artificial.

## Funcionalidades implementadas

- Template Java 25 com Maven e JUnit 5.
- Geração automática de projetos Java.
- Validação dos nomes dos projetos.
- Testes automatizados dos scripts Python com unittest.
- Integração contínua com GitHub Actions.
- Análise estática de código com Checkstyle.
- Ambiente isolado de desenvolvimento com Docker.
- Integração com o agente de IA Claude Code.
- Configuração de permissões e instruções do agente.
- Inicialização automática do agente através do run_agent.py.

## Requisitos

- Python 3.13.
- Docker em funcionamento (Docker Desktop no Windows).
- Git.
- Conta Claude com acesso ao Claude Code.

### Requisitos opcionais para execução fora do Docker

- Java 25.
- Maven.

## Como utilizar

### Criação de um projeto

Na raiz do repositório, executar:

```bash
python scripts/create_project.py meu-projeto
```

O projeto será criado em:

```text
generated/meu-projeto/
```

### Validação local do projeto

Caso Java e Maven estejam instalados no computador,
é possível executar os testes do projeto gerado:

```bash
cd generated/meu-projeto
mvn clean test
```

Este comando executa a análise estática com Checkstyle,
compila o código e corre os testes automatizados com JUnit.

## Ambiente isolado do agente de IA

A harness disponibiliza uma sandbox baseada em Docker para executar
o Claude Code num ambiente isolado de desenvolvimento Java.

### Construção da imagem do agente

A partir da raiz do repositório, executar:

```bash
docker build -f templates/java-basic/Dockerfile.agent -t java-harness-agent templates/java-basic
```

A imagem inclui Java 25, Maven, Git e Claude Code.

A construção da imagem apenas necessita de ser realizada
inicialmente ou quando existirem alterações ao ambiente.

### Inicialização do agente de IA

Após a criação do projeto e da imagem Docker,
executar a partir da raiz do repositório:

```bash
python scripts/run_agent.py meu-projeto
```

Realizar a autenticação no Claude Code quando solicitada.

O script cria um novo contentor a partir da imagem
java-harness-agent e inicializa o Claude Code dentro do
diretório de trabalho do projeto (/workspace).

O agente carrega automaticamente as instruções presentes
no CLAUDE.md e as configurações de permissões definidas
no ficheiro .claude/settings.json.

O agente pode desenvolver funcionalidades, criar testes
e validar o código através do Maven dentro do contentor.

### Segurança e isolamento

A sandbox apresenta os seguintes mecanismos de segurança:

- Execução com um utilizador sem privilégios de root.
- Remoção de todas as capacidades Linux do contentor
  através de --cap-drop=ALL.
- Impedimento da aquisição de privilégios adicionais
  através de --security-opt=no-new-privileges.
- Partilha apenas do diretório do projeto através de um bind mount.
- Ausência de acesso direto ao Docker Engine através do seu socket.
- Configuração das permissões do Claude Code através do settings.json.
- Remoção automática do contentor após o encerramento da sessão.

Os ficheiros do projeto permanecem no computador do utilizador,
mesmo após a remoção do contentor.

### Limitações

- O contentor necessita de acesso à Internet.
- O agente pode modificar os ficheiros do projeto partilhado.
- A autenticação do Claude Code não é persistente entre contentores.
- A imagem Docker deve ser construída antes da execução do agente.
- As configurações de permissões fornecem uma camada adicional
  de controlo, mas não garantem um isolamento absoluto.
- Os projetos previamente gerados não são atualizados
  automaticamente quando o template é alterado.
- Ambientes que utilizam certificados personalizados podem
  necessitar de configurações adicionais durante a construção
  da imagem.

## Testes da harness

### Testes dos scripts Python

Para executar os testes automatizados dos scripts Python
da harness, executar na raiz do repositório:

```bash
python -m unittest discover -s tests -v
```

São testados os scripts:

- create_project.py
- run_agent.py

Os testes do run_agent.py utilizam mocks para simular
a execução dos comandos Docker, sem criar contentores reais.

### Testes do template Java

Para executar localmente os testes do template Java:

```bash
cd templates/java-basic
mvn clean test
```

### Validação do template com Docker

A partir da raiz do repositório, executar:

```bash
docker build -t java-basic-test templates/java-basic
docker run --rm java-basic-test
```

Esta validação permite testar o template Java num ambiente
independente das instalações locais de Java e Maven.

## Integração contínua

A harness utiliza GitHub Actions para executar automaticamente
as verificações de qualidade a cada push e pull request.

Atualmente, são realizadas as seguintes verificações:

- Testes automatizados dos scripts Python.
- Compilação, análise estática e testes do template Java.
- Construção e validação da imagem Docker do template Java.

## Próximas funcionalidades

- Validação automática da imagem Docker do agente na CI.
- Melhorias na configuração dos projetos gerados.
- Documentação de arquitetura e decisões técnicas.
