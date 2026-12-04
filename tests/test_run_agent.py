import unittest
from unittest.mock import patch, Mock
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts import run_agent

class TestRunAgent(unittest.TestCase):
    #Testa se recebe algum nome de projeto
    def test_missing_project_name(self):
        #Mock: objeto que simula o comportamento de outro objeto ou funcao durante um teste (no lugar do docker teremos o mock)
        #Ou seja, verifica se o script enviar o comando certo ao docker sem precisar executar ele
        #patch no caso substitui uma funcao real
        with patch("sys.argv", ["run_agent.py"]):
            result = run_agent.main()

        self.assertEqual(result, 1)
    #Test se o nome do projeto é válido
    def test_invalid_project_name(self):
        #Simula a execução de: python scripts/run_agent.py "Projeto Inválido"
        with patch("sys.argv", ["run_agent.py", "Projeto Inválido"]):
            result = run_agent.main()

        self.assertEqual(result, 1)
    #Testa se o projeto recebido como argumento existe
    def test_nonexistent_project(self):
        #Cria um diretório temporário que é eliminado ao sairmos do bloco with
        with TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "scripts").mkdir()
            (root / "generated").mkdir()
            #Faz com que o run_agent considere este diretório temporário como a localização, não o diretório verdadeiro
            with patch.object(run_agent, "__file__",
                              str(root / "scripts" / "run_agent.py")):
                with patch("sys.argv", ["run_agent.py", "projeto-inexistente"]):
                    result = run_agent.main()

            self.assertEqual(result, 1)
    #Testa se caso o projeto existir, se ele contém o settings.json
    def test_missing_settings(self):
        with TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "scripts").mkdir()
            (root / "generated" / "projeto-teste").mkdir(parents=True)

            with patch.object(run_agent, "__file__",
                              str(root / "scripts" / "run_agent.py")):
                with patch("sys.argv", ["run_agent.py", "projeto-teste"]):
                    result = run_agent.main()

            self.assertEqual(result, 1)
    #Verifica se o script envia os comandos corretos e esperados ao Docker
    def test_valid_project(self):
        with TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "scripts").mkdir()

            project = root / "generated" / "projeto-teste"
            settings = project / ".claude" / "settings.json"
            #Cria o arquivo de configurações
            settings.parent.mkdir(parents=True)
            settings.write_text("{}", encoding="utf-8")

            with patch.object(run_agent, "__file__",
                              str(root / "scripts" / "run_agent.py")):
                with patch("sys.argv", ["run_agent.py", "projeto-teste"]):
                    #Substitui a execução do docker por um mock
                    with patch("scripts.run_agent.subprocess.run") as mock_run:
                        #Simula execução bem sucedida
                        mock_run.return_value = Mock(returncode=0)

                        result = run_agent.main()
                        #Verifica se todas as configurações de inicialização estão corretas
                        mock_run.assert_called_once_with([
                            "docker", "run",
                            "--rm",
                            "-it",
                            "--cap-drop=ALL",
                            "--security-opt=no-new-privileges",
                            "--mount",
                            f"type=bind,source={project.resolve()},target=/workspace",
                            "java-harness-agent",
                            "claude"
                        ])

            self.assertEqual(result, 0)
    #Testa se o executável do Docker está disponível no computador
    def test_docker_not_found(self):
        with TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "scripts").mkdir()

            project = root / "generated" / "projeto-teste"
            settings = project / ".claude" / "settings.json"

            settings.parent.mkdir(parents=True)
            settings.write_text("{}", encoding="utf-8")

            with patch.object(run_agent, "__file__",
                              str(root / "scripts" / "run_agent.py")):
                with patch("sys.argv", ["run_agent.py", "projeto-teste"]):
                    with patch("scripts.run_agent.subprocess.run") as mock_run:
                        #Simula o lançamento de uma exceção (testa o tratamento de exceçoes do run_agent.py)
                        mock_run.side_effect = FileNotFoundError

                        result = run_agent.main()

            self.assertEqual(result, 1)
    #Testa se caso o docker tiver instalado corretamente, se ele consegue executar o container corretamente
    def test_docker_failure(self):
        with TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "scripts").mkdir()

            project = root / "generated" / "projeto-teste"
            settings = project / ".claude" / "settings.json"

            settings.parent.mkdir(parents=True)
            settings.write_text("{}", encoding="utf-8")

            with patch.object(run_agent, "__file__",
                              str(root / "scripts" / "run_agent.py")):
                with patch("sys.argv", ["run_agent.py", "projeto-teste"]):
                    with patch("scripts.run_agent.subprocess.run") as mock_run:
                        #Código 125 indica um erro no comando "docker run"
                        mock_run.return_value = Mock(returncode=125)

                        result = run_agent.main()

            self.assertEqual(result, 125)
if __name__ == "__main__":
    unittest.main()