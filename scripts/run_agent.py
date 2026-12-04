
import re
import subprocess
import sys
from pathlib import Path


def main():
    if len(sys.argv) != 2:
        print("Uso: python scripts/run_agent.py nome-do-projeto")
        return 1
    #Recebe o nome do projeto
    project_name = sys.argv[1]
           #Valida o formato do nome
    if not re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", project_name):
        print("Erro: nome de projeto inválido.")
        return 1

    root = Path(__file__).resolve().parent.parent
    generated = (root / "generated").resolve()
    project = (generated / project_name).resolve()
    #Verifica se o projeto existe
    if project.parent != generated or not project.is_dir():
        print("Erro: projeto não encontrado.")
        return 1

    if not (project / ".claude" / "settings.json").is_file():
        print("Erro: configurações de permissões não encontradas.")
        return 1
    #Comando docker e suas restrições
    command = [
        "docker", "run",
        "--rm",
        "-it",
        "--cap-drop=ALL",
        "--security-opt=no-new-privileges",
        "--mount",
        f"type=bind,source={project},target=/workspace",
        "java-harness-agent",
        #Comando que inicializa o agente
        "claude"
    ]

    print(f"Iniciando agente no projeto '{project_name}'...")

    #Executa o comando automaticamente e retorna o código de saída da execução
    try:
        return subprocess.run(command).returncode
    except FileNotFoundError:
        print("Erro: Docker não encontrado.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
