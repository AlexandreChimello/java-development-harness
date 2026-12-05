import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
import os
from unittest.mock import patch


class TestCreateProject(unittest.TestCase):
# setUp executa antes dos testes e cria um ambiente temporário, copiando o gerador e template para lá
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)

        self.root = Path(self.temp.name)
        repository = Path(__file__).resolve().parent.parent

        (self.root / "scripts").mkdir()

        shutil.copy2(
            repository / "scripts" / "create_project.py",
            self.root / "scripts" / "create_project.py"
        )

        shutil.copytree(
            repository / "templates" / "java-basic",
            self.root / "templates" / "java-basic",
            ignore=shutil.ignore_patterns("target", ".idea", "*.iml")
        )
        #Contém as variáveis de ambiente, altera o dicionário temporariamente
        git_env = patch.dict(os.environ, {
            "GIT_AUTHOR_NAME": "Harness Test",
            "GIT_AUTHOR_EMAIL": "test@example.com",
            "GIT_COMMITTER_NAME": "Harness Test",
            "GIT_COMMITTER_EMAIL": "test@example.com"
        })
        #Ativa a alteração, faz uma limpeza após o teste e no final restaura as variáveis originais
        git_env.start()
        self.addCleanup(git_env.stop)

    def run_generator(self, *args):
        return subprocess.run(
            [
                sys.executable,
                str(self.root / "scripts" / "create_project.py"),
                *args
            ],
            capture_output=True,
            text=True
        )
# verifica se o projeto é criado com os arquivos corretos
    def test_creates_project(self):
        result = self.run_generator("calculadora")
# estilo o assertEquals do JUnit
        self.assertEqual(result.returncode, 0)

        project = self.root / "generated" / "calculadora"

        self.assertTrue((project / "pom.xml").exists())
        self.assertTrue(
            (project / "src/main/java/com/example/App.java").exists()
        )
        self.assertTrue(
            (project / "src/test/java/com/example/AppTest.java").exists()
        )

        pom = (project / "pom.xml").read_text(encoding="utf-8")
        self.assertIn("<artifactId>calculadora</artifactId>", pom)

        self.assertTrue((project / "CLAUDE.md").exists())

# verifica se a harness impede nomes duplicados
    def test_rejects_duplicate_name(self):
        self.run_generator("calculadora")
        result = self.run_generator("calculadora")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("já existe", result.stdout)
# verifica se harness verifica nomes com caracteres inválidos
    def test_rejects_invalid_name(self):
        result = self.run_generator("MeuProjeto")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Erro:", result.stdout)
# verifica se o nome do projeto é obrigatório
    def test_requires_project_name(self):
        result = self.run_generator()

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Uso:", result.stdout)
# verifica se o arquivo json tem os controles de permissão esperados
    def test_creates_claude_permissions(self):
        result = self.run_generator("permissions-demo")

        self.assertEqual(result.returncode, 0)

        project = self.root / "generated" / "permissions-demo"
        settings = project / ".claude" / "settings.json"

        self.assertTrue(settings.exists())

        config = json.loads(settings.read_text(encoding="utf-8"))
        permissions = config["permissions"]

        self.assertEqual(permissions["defaultMode"], "default")

        self.assertEqual(
            permissions["disableBypassPermissionsMode"],
            "disable"
        )

        self.assertIn("PowerShell(mvn *)", permissions["ask"])
        self.assertIn("Bash(mvn *)", permissions["ask"])
        self.assertIn("PowerShell(docker *)", permissions["ask"])
        self.assertIn("Bash(docker *)", permissions["ask"])

        self.assertIn("Read(./.env)", permissions["deny"])
        self.assertIn("Read(./.env.*)", permissions["deny"])
        self.assertIn("Read(./secrets/**)", permissions["deny"])
        self.assertIn("PowerShell(git push *)", permissions["deny"])
        self.assertIn("Bash(git push *)", permissions["deny"])

    def test_initializes_git_repository(self):

        result = self.run_generator("git-test")

        self.assertEqual(result.returncode, 0)

        project = self.root / "generated" / "git-test"

        self.assertTrue((project / ".git").is_dir())
        self.assertTrue((project / ".gitignore").is_file())

        git_result = subprocess.run(
            ["git", "branch", "--show-current"],
            cwd=project,
            capture_output=True,
            text=True,
            check=True
        )

    def test_creates_initial_commit(self):
        result = self.run_generator("commit-test")

        self.assertEqual(result.returncode, 0)

        project = self.root / "generated" / "commit-test"

        git_result = subprocess.run(
            ["git", "log", "-1", "--format=%s"],
            cwd=project,
            capture_output=True,
            text=True,
            check=True
        )

        self.assertEqual(
            git_result.stdout.strip(),
            "Initial project setup"
        )
        #Testa a normalizaçao de final de linha entre Linux e Windows
    def test_normalizes_line_endings(self):
        template_file = (
            self.root / "templates" / "java-basic" / "CLAUDE.md"
        )

        template_file.write_bytes(b"First line\r\nSecond line\r\n")

        result = self.run_generator("line-endings-test")

        self.assertEqual(result.returncode, 0)

        project = self.root / "generated" / "line-endings-test"

        content = (project / "CLAUDE.md").read_bytes()

        self.assertEqual(content, b"First line\nSecond line\n")

    def test_creates_ci_workflow(self):
        result = self.run_generator("ci-test")

        self.assertEqual(result.returncode, 0)

        project = self.root / "generated" / "ci-test"
        workflow = project / ".github" / "workflows" / "ci.yml"

        self.assertTrue(workflow.is_file())

        content = workflow.read_text(encoding="utf-8")

        self.assertIn("test-java:", content)
        self.assertIn("test-docker:", content)
        self.assertIn("mvn --batch-mode clean test", content)
        self.assertIn("docker build", content)
        self.assertIn("docker run", content)
if __name__ == "__main__":
    unittest.main()
