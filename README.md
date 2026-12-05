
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
- Inicialização automática de repositórios Git independentes.
- Criação automática do commit inicial de cada projeto.
- Configuração do .gitignore e .gitattributes.
- Normalização dos finais de linha entre Windows e Linux.
- Integração do Git com a sandbox Docker.
- Configuração automática de integração contínua nos projetos gerados.



## Requisitos

- Python 3.13.
- Docker em funcionamento (Docker Desktop no Windows).
- Git.
- Conta Claude com acesso ao Claude Code.
- 
O Git deve possuir uma identidade de utilizador configurada
para permitir a criação automática do commit inicial.

Caso ainda não esteja configurada, executar:

```bash
git config --global user.name "Nome do utilizador"
git config --global user.email "email@exemplo.com"
```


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


## Controlo de versões

Cada projeto gerado possui um repositório Git independente
do repositório da harness.

Durante a criação do projeto, a harness realiza
automaticamente as seguintes operações:

1. Inicialização do repositório Git com a branch main.
2. Adição dos ficheiros, respeitando o .gitignore.
3. Criação do commit inicial com a mensagem "Initial project setup".

O ficheiro .gitattributes estabelece a utilização de finais
de linha LF, garantindo a normalização dos ficheiros de texto
versionados entre Windows e Linux.

A harness também normaliza os finais de linha dos ficheiros
de texto conhecidos durante a geração do projeto.

O Git encontra-se disponível dentro da sandbox Docker,
permitindo ao agente consultar o histórico e identificar
alterações realizadas no código.

O diretório /workspace está configurado como safe.directory
na imagem Docker, permitindo a utilização do repositório
partilhado apesar das diferenças de propriedade dos ficheiros.

Os repositórios são inicialmente locais, não sendo criado
automaticamente nenhum repositório remoto no GitHub.

Os commits posteriores devem ser realizados ou autorizados
pelo utilizador.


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

Atualmente, são realizadas as seguintes verificações:

- Testes automatizados dos scripts Python.
- Compilação, análise estática e testes do template Java.
- Construção e validação da imagem Docker do template Java.
- Construção e validação da imagem Docker do agente.
- Verificação da execução do agente com um utilizador não-root.
- Validação do repositório Git dentro da sandbox Docker.


### Integração contínua dos projetos gerados

Cada projeto gerado inclui um workflow GitHub Actions
no ficheiro .github/workflows/ci.yml.

O workflow possui dois jobs independentes:

- test-java: compilação, análise estática com Checkstyle
  e execução dos testes JUnit através do Maven.
- test-docker: construção da imagem Docker e execução
  dos testes num ambiente isolado.

Para ativar a integração contínua, o utilizador deve criar
um repositório vazio no GitHub e, a partir da raiz do
projeto gerado, executar:

```bash
git remote add origin URL_DO_REPOSITORIO
git push -u origin main
```

As verificações serão executadas automaticamente
a cada push e pull request, desde que o GitHub Actions
esteja ativado no repositório.

A configuração do workflow é realizada automaticamente
pela harness. A criação e associação do repositório
remoto são realizadas manualmente pelo utilizador.


## Documentação

A documentação detalhada do projeto encontra-se
disponível nos seguintes ficheiros:

- [Arquitetura](docs/architecture.md)
- [Decisões técnicas](docs/technical-decisions.md)
- [Limitações e segurança](docs/limitations.md)
- [Demonstração da harness](docs/demonstration.md)

## Aplicação de demonstração

A harness foi utilizada para desenvolver o Expense Tracker,
uma aplicação Java de gestão de despesas através
da linha de comandos.

O desenvolvimento foi realizado com o apoio do Claude Code
dentro do ambiente Docker, utilizando testes automatizados,
análise estática, controlo de versões e integração contínua.

Para mais informações, consultar os
[exemplos de utilização](examples/README.md).


