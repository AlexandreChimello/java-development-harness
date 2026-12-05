
# Limitações e Segurança

## 1. Âmbito da harness

A Java Development Harness foi desenvolvida para suportar
pequenos projetos Java, especialmente aplicações de
linha de comandos.

Não foi concebida para suportar automaticamente todas
as linguagens de programação, frameworks ou arquiteturas
de software.

A inclusão de novas tecnologias poderá exigir alterações
aos templates e aos ambientes Docker.

## 2. Isolamento do agente

O agente de IA é executado dentro de um contentor Docker,
com as seguintes restrições:

- Utilizador sem privilégios de root.
- Remoção das capacidades Linux através de --cap-drop=ALL.
- Impedimento da aquisição de novos privilégios através
  de --security-opt=no-new-privileges.
- Ausência de montagem do socket do Docker Engine.
- Partilha apenas do diretório do projeto através
  de um bind mount.

Estas restrições reduzem o acesso do agente aos recursos
do computador anfitrião.

Contudo, os contentores Docker não garantem isolamento
absoluto e podem estar sujeitos a vulnerabilidades
da plataforma ou das ferramentas instaladas.

## 3. Acesso aos ficheiros

O agente possui acesso de leitura e escrita aos ficheiros
do projeto partilhado.

Consequentemente, pode modificar ou eliminar ficheiros
dentro desse diretório.

O Git permite recuperar conteúdos anteriormente versionados,
mas não garante a recuperação de ficheiros não versionados
ou de alterações ainda não registadas.

O diretório .git também está acessível dentro do projeto
partilhado, não constituindo uma cópia de segurança
independente do contentor.

A revisão humana e a manutenção de cópias remotas
continuam a ser importantes.

## 4. Permissões do agente

O ficheiro .claude/settings.json define regras adicionais
de autorização e restrição para as ferramentas do agente.

São utilizadas regras relacionadas com:

- Execução de comandos Maven.
- Execução de comandos Docker.
- Leitura de ficheiros de ambiente.
- Leitura de diretórios de informações confidenciais.
- Execução de determinados comandos git push.

Estas permissões não substituem o isolamento fornecido
pelo sistema operativo e pelo Docker.

As restrições de leitura não garantem que um ficheiro
não possa ser acedido através de outros mecanismos.

Como os ficheiros de configuração fazem parte do projeto
partilhado, a sua proteção também não é absoluta.

O CLAUDE.md contém instruções comportamentais e não deve
ser considerado um mecanismo técnico de segurança.

## 5. Acesso à Internet

O contentor possui acesso à Internet para permitir:

- Comunicação com os serviços do Claude Code.
- Autenticação do utilizador.
- Obtenção de dependências Maven.

Não foram implementadas restrições específicas
sobre os destinos das ligações de rede.

Consequentemente, não é recomendado disponibilizar
informações confidenciais ou credenciais desnecessárias
dentro do projeto partilhado.

## 6. Autenticação do agente

Os contentores são removidos automaticamente após
o encerramento da sessão.

A autenticação do Claude Code não é persistente,
pelo que poderá ser necessário realizar novamente
a autenticação ao iniciar uma nova sessão.

Não foi realizada a partilha das credenciais pessoais
do computador anfitrião com o contentor.

A autenticação e a disponibilidade do serviço dependem
do fornecedor do agente de IA.

## 7. Dependência do Claude Code

A integração atual foi desenvolvida especificamente
para o Claude Code.

A utilização de outro agente poderá exigir:

- Alterações à imagem Docker.
- Alterações ao script de inicialização.
- Novos ficheiros de configuração.
- Mecanismos de autenticação diferentes.

A utilização do agente também depende da disponibilidade
do serviço e do acesso autorizado do utilizador.

## 8. Construção da imagem Docker

A imagem Docker do agente deve ser construída antes
da utilização do script run_agent.py.

Alterações ao Dockerfile.agent exigem a reconstrução
da imagem.

A construção pode depender da disponibilidade
de serviços externos utilizados para obter as imagens
base e instalar as ferramentas.

## 9. Certificados e ligações HTTPS

Durante o desenvolvimento foram identificados problemas
de validação de certificados HTTPS num computador
com um certificado personalizado do Kaspersky.

Foi disponibilizada uma configuração opcional para
fornecer um certificado de confiança durante a construção
da imagem Docker, através do mecanismo de build secrets.

Caso seja necessário fornecer um certificado CA adicional,
pode ser utilizado o seguinte comando, substituindo
o caminho pelo ficheiro PEM de confiança:

```bash
docker build --secret "id=custom_ca,src=CAMINHO_CERTIFICADO" -f templates/java-basic/Dockerfile.agent -t java-harness-agent templates/java-basic
```

O certificado não deve ser adicionado ao repositório Git.

O certificado fornecido é instalado no ambiente da imagem,
pelo que a imagem resultante deve ser tratada como uma
imagem com uma configuração de confiança personalizada.

Durante algumas execuções do Maven foram também observados
avisos de validação de certificados relacionados com
o repositório maven.java.net.

Estes avisos não impediram as validações realizadas.

Não foi desativada a verificação de certificados HTTPS
para contornar estes problemas.

## 10. Controlo de versões

A criação do commit inicial depende da existência
de uma identidade Git configurada.

Caso um comando Git falhe durante a criação do projeto,
poderão permanecer ficheiros parcialmente configurados
no diretório generated.

Os repositórios remotos não são criados automaticamente.

A criação e associação de um repositório GitHub são
responsabilidades do utilizador.

A configuração safe.directory permite utilizar o repositório
partilhado dentro do contentor, devendo ser utilizada
apenas com projetos considerados de confiança.

A criação de commits posteriores deve ser realizada
preferencialmente pelo utilizador, após revisão do código.

## 11. Atualização dos templates

Os projetos são criados através da cópia do template
existente no momento da sua geração.

Alterações posteriores ao template não são propagadas
automaticamente para projetos anteriormente gerados.

Esta abordagem garante independência entre projetos,
mas exige atualizações manuais quando necessário.

## 12. Integração contínua

Os workflows dos projetos gerados apenas são executados
depois de o projeto ser associado a um repositório GitHub
com GitHub Actions ativado.

A CI valida a instalação e o funcionamento básico
da imagem Docker do agente.

Não é realizada autenticação no Claude Code nem geração
automática de código por IA durante a CI.

## 13. Limitações das validações

Os testes automatizados permitem identificar falhas
nos comportamentos definidos, mas não garantem
a inexistência de defeitos.

O Checkstyle verifica regras específicas de qualidade
e estilo, não constituindo uma análise completa
de vulnerabilidades ou da segurança do código.

O código produzido pelo agente deve continuar a ser
revisto pelo utilizador.

## 14. Possíveis melhorias futuras

- Suporte para outras linguagens e agentes de IA.
- Persistência controlada da autenticação.
- Automatização da criação de repositórios remotos.
- Restrições adicionais de acesso à rede.
- Limites de utilização de CPU e memória.
- Melhoria da gestão de falhas durante a geração.
- Atualização controlada de projetos existentes.
- Análise de segurança das dependências.
- Automatização adicional das verificações de isolamento.
- Integração de mecanismos de Continuous Deployment.
