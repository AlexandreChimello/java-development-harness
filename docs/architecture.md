
# Arquitetura da Java Development Harness

## 1. Visão geral

A Java Development Harness foi desenvolvida com o objetivo de
automatizar a configuração, o desenvolvimento e a validação de
pequenos projetos Java, incluindo a utilização de agentes de
inteligência artificial.

A arquitetura é modular, permitindo separar a geração de projetos,
a gestão do ambiente de desenvolvimento, o controlo de versões
e os mecanismos de validação.

## 2. Estrutura do repositório

```text
java-development-harness/
├── .github/
│   └── workflows/
│       └── ci.yml
├── templates/
│   └── java-basic/
│       ├── .claude/
│       │   └── settings.json
│       ├── .github/
│       │   └── workflows/
│       │       └── ci.yml
│       ├── src/
│       │   ├── main/java/
│       │   └── test/java/
│       ├── .gitignore
│       ├── .gitattributes
│       ├── CLAUDE.md
│       ├── Dockerfile
│       ├── Dockerfile.agent
│       ├── checkstyle.xml
│       └── pom.xml
├── scripts/
│   ├── create_project.py
│   └── run_agent.py
├── tests/
│   ├── test_create_project.py
│   └── test_run_agent.py
├── generated/
├── docs/
├── examples/
├── .gitignore
└── README.md
```

O diretório generated é criado durante a utilização da harness
e não é versionado no repositório principal.

## 3. Componentes da arquitetura

### 3.1. Template Java

O template contém a estrutura inicial de um projeto Java,
incluindo:

- Java 25.
- Configuração Maven.
- Código inicial.
- Testes JUnit 5.
- Regras de análise estática com Checkstyle.
- Configurações Git.
- Workflow de integração contínua.
- Configurações e instruções do agente de IA.
- Configurações Docker.

O template permite criar projetos com uma configuração
consistente e reutilizável.

### 3.2. Gerador de projetos

O script create_project.py é responsável por:

1. Receber e validar o nome do projeto.
2. Verificar se o projeto já existe.
3. Copiar o template para o diretório generated.
4. Atualizar o identificador do projeto no pom.xml.
5. Normalizar os finais de linha dos ficheiros de texto conhecidos.
6. Inicializar um repositório Git independente.
7. Criar o commit inicial.

O gerador não necessita de intervenção de um agente de IA.

### 3.3. Ambiente Docker

A harness utiliza duas imagens Docker com responsabilidades
diferentes.

#### Dockerfile

Define o ambiente utilizado para compilar e validar
os projetos Java.

Inclui Java e Maven e executa os testes automatizados
e as verificações de qualidade.

#### Dockerfile.agent

Define o ambiente isolado de desenvolvimento do agente.

Inclui:

- Java 25.
- Maven.
- Git.
- Claude Code.
- Utilizador sem privilégios de root.
- Configuração Git para o diretório /workspace.

A separação das imagens permite validar o código sem
necessitar de instalar ou autenticar o agente de IA.

### 3.4. Inicialização do agente

O script run_agent.py é responsável por:

1. Validar o nome do projeto.
2. Verificar a existência do projeto gerado.
3. Verificar a presença do ficheiro de permissões.
4. Criar um novo contentor Docker.
5. Partilhar o diretório do projeto com o contentor.
6. Aplicar as restrições de segurança.
7. Inicializar o Claude Code.

O projeto é disponibilizado no diretório /workspace
através de um bind mount.

Após o encerramento da sessão, o contentor é removido,
mas os ficheiros do projeto permanecem no computador
do utilizador.

### 3.5. Configuração do agente de IA

A integração com o Claude Code utiliza dois ficheiros:

- CLAUDE.md: contém instruções sobre desenvolvimento,
  validação, organização do código e comportamento do agente.
- .claude/settings.json: define regras de permissões
  para as ferramentas utilizadas pelo agente.

Estes ficheiros são reconhecidos automaticamente
pelo Claude Code.

As instruções orientam o comportamento do agente,
enquanto as permissões e o ambiente Docker fornecem
camadas adicionais de controlo.

### 3.6. Controlo de versões

Cada projeto gerado possui um repositório Git independente.

A criação automática do commit inicial permite registar
o estado original do projeto e comparar posteriormente
as alterações efetuadas pelo agente.

O controlo de versões permite:

- Consultar o histórico.
- Identificar alterações.
- Trabalhar com branches independentes.
- Rever código através de pull requests.
- Recuperar versões anteriores.

A criação de repositórios remotos é realizada manualmente
pelo utilizador.

### 3.7. Validação e integração contínua

Existem dois níveis de integração contínua.

A CI da harness valida:

- Os scripts Python.
- O template Java.
- A imagem Docker de validação.
- A imagem Docker do agente.
- A integração do Git com a sandbox.

A CI dos projetos gerados valida:

- A compilação do código Java.
- A execução dos testes JUnit.
- A análise estática com Checkstyle.
- A execução dos testes num ambiente Docker.

## 4. Fluxo de funcionamento

```mermaid
flowchart TD
    A[Utilizador] --> B[create_project.py]
    T[Template Java] --> B
    B --> C[Projeto gerado]
    C --> D[Repositório Git independente]
    C --> E[run_agent.py]
    I[Imagem Docker do agente] --> E
    E --> F[Contentor Docker]
    F --> G[Claude Code]
    G --> H[Implementação e testes]
    H --> J[Validação com Maven]
    J --> K[Revisão humana]
    K --> L[Commit e push]
    L --> M[GitHub Actions]
    M --> N[Validação automática]
```

## 5. Separação de responsabilidades

O utilizador é responsável pela definição dos requisitos,
aprovação das alterações, revisão do código e gestão
dos commits e merges.

O agente de IA é responsável por analisar os requisitos,
propor soluções, implementar funcionalidades e executar
as validações disponíveis.

A harness é responsável por disponibilizar o ambiente,
as ferramentas e os mecanismos de automatização necessários
para suportar este processo.
