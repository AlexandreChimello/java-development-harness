
# Decisões Técnicas

## 1. Java 25

Java foi escolhido como linguagem principal dos projetos
gerados pela harness.

A utilização de Java 25 permite trabalhar com uma versão LTS
da linguagem e com ferramentas modernas de desenvolvimento.

A versão utilizada é definida na configuração Maven
e nos ambientes Docker.

## 2. Maven

Maven foi escolhido como ferramenta de gestão de dependências,
compilação e automatização do processo de build.

A utilização do Maven permite centralizar a configuração
do projeto no ficheiro pom.xml e integrar diferentes
ferramentas de validação.

O comando mvn clean test permite executar a análise
estática, compilar o código e correr os testes automatizados.

Gradle seria uma alternativa possível, mas Maven foi
escolhido pela sua estrutura declarativa e simplicidade
de configuração para os projetos pretendidos.

## 3. JUnit 5

JUnit 5 foi escolhido para implementar os testes automatizados
dos projetos Java.

Permite validar funcionalidades, testar situações inválidas
e identificar regressões durante o desenvolvimento.

A utilização de testes parametrizados permite verificar
diferentes entradas sem duplicar desnecessariamente código.

## 4. Checkstyle

Checkstyle foi escolhido para realizar análise estática
e verificar regras de estilo do código Java.

A configuração é integrada no ciclo de vida do Maven,
permitindo que violações das regras provoquem uma falha
na validação do projeto.

Foram definidas regras relacionadas com:

- Utilização de tabulações.
- Imports com wildcard.
- Nomenclatura dos métodos.

A utilização de Checkstyle complementa os testes JUnit,
mas não substitui a validação funcional.

## 5. Python

Python foi escolhido para implementar os scripts
de automatização da harness.

A sua biblioteca padrão disponibiliza funcionalidades
para manipular ficheiros, validar argumentos e executar
comandos de ferramentas externas.

Foram utilizadas bibliotecas como:

- pathlib.
- shutil.
- re.
- subprocess.
- unittest.
- unittest.mock.

Esta escolha permitiu desenvolver os scripts sem
adicionar dependências Python externas.

## 6. Docker

Docker foi escolhido para fornecer um ambiente
isolado e reproduzível de desenvolvimento.

A utilização de contentores reduz a dependência
das configurações existentes no computador do utilizador.

Em comparação com máquinas virtuais completas,
os contentores permitem uma abordagem geralmente
mais leve para os pequenos projetos Java pretendidos.

Foram criadas duas imagens distintas:

- Uma imagem dedicada à validação do código.
- Uma imagem dedicada à execução do agente de IA.

Esta separação evita que os testes da aplicação dependam
da disponibilidade ou autenticação do agente.

## 7. Claude Code

Claude Code foi escolhido como agente de inteligência
artificial para demonstrar a integração com a harness.

O agente permite:

- Analisar o código existente.
- Interpretar instruções do projeto.
- Propor planos de implementação.
- Criar e modificar ficheiros.
- Executar comandos de validação.
- Identificar e corrigir erros.

A integração aproveita os mecanismos nativos do Claude Code,
nomeadamente o CLAUDE.md e o settings.json.

Desta forma, não foi necessário implementar um sistema
próprio de comunicação com o modelo de IA.

## 8. Aprovação humana

Foi adotado um processo de desenvolvimento com supervisão
humana sobre o trabalho realizado pelo agente.

O processo consiste em:

1. Definir os requisitos.
2. Solicitar um plano de implementação ao agente.
3. Rever e aprovar o plano.
4. Autorizar as alterações necessárias.
5. Executar os testes automatizados.
6. Rever o código produzido.
7. Realizar commit e push.
8. Validar a integração contínua.

A aprovação humana permite reduzir o risco de alterações
indesejadas e manter a responsabilidade do desenvolvimento
no utilizador.

## 9. Git e GitHub

Git foi escolhido como ferramenta de controlo de versões.

Cada projeto possui um histórico independente, permitindo
acompanhar a evolução do código e identificar as alterações
realizadas durante o desenvolvimento.

Foi adotada uma estratégia de feature branching,
com commits incrementais e integração na branch main
através de pull requests.

GitHub foi utilizado para alojar os repositórios remotos
e disponibilizar mecanismos de revisão e integração contínua.

## 10. GitHub Actions

GitHub Actions foi escolhido por permitir integrar diretamente
a automatização com os repositórios GitHub.

Foram implementados workflows independentes para a harness
e para os projetos gerados.

Esta separação permite validar tanto a infraestrutura
de desenvolvimento como as aplicações produzidas.

Não foi implementado Continuous Deployment, uma vez que
o objetivo principal consiste na criação de um ambiente
de desenvolvimento e validação, e não na publicação
automática de aplicações.

## 11. Compatibilidade entre Windows e Linux

Durante o desenvolvimento foram identificados problemas
relacionados com a utilização de projetos Windows dentro
de contentores Linux.

### Propriedade dos ficheiros

O Git recusava a utilização do repositório partilhado
devido à diferença entre o proprietário dos ficheiros
e o utilizador do contentor.

A solução consistiu em configurar especificamente
o diretório /workspace como safe.directory na imagem Docker.

Não foi desativada globalmente a proteção de propriedade
dos repositórios Git.

### Finais de linha

As diferenças entre CRLF, utilizado frequentemente no Windows,
e LF, utilizado no Linux, provocavam alterações inesperadas
no estado dos repositórios.

A solução consistiu em:

- Utilizar o ficheiro .gitattributes.
- Normalizar os finais de linha durante a geração do projeto.
- Criar testes automatizados para validar a normalização.

## 12. Testes dos scripts Python

Foi utilizado unittest para testar os scripts da harness.

Os testes do gerador utilizam diretórios temporários,
evitando modificar os projetos reais.

Os testes do inicializador do agente utilizam mocks
para simular a execução dos comandos Docker.

Esta abordagem permite testar a lógica dos scripts
sem criar contentores reais nem autenticar o Claude Code
durante cada teste.

As verificações de integração com Docker são realizadas
separadamente através da CI e de testes manuais.

## 13. Reprodutibilidade

A utilização de templates, Dockerfiles, configurações Maven
e workflows de CI permite reduzir diferenças entre ambientes
de desenvolvimento.

A versão do Java e a versão do Claude Code são explicitamente
definidas nas configurações da harness.

Contudo, a utilização de imagens base, serviços externos
e dependências obtidas através da Internet não garante
uma reprodutibilidade binária absoluta.
