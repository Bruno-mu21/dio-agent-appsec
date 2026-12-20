import unittest

from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1]

SKILL = "skills/vulnerability-analysis/SKILL.md"


class TestProjeto(unittest.TestCase):

    # Teste 8 - Existência dos arquivos
    def test_arquivos_obrigatorios(self):

        arquivos = [
            "AGENTS.md",
            "README.md",
            "app.py",
            "agent/persona.md",
            "agent/knowledge/security-basics.md",
            "skills/vulnerability-analysis/SKILL.md",
            "skills/vulnerability-analysis/README.md",
            "evidencias/README.md"
        ]

        for arquivo in arquivos:

            caminho = RAIZ / arquivo

            with self.subTest(arquivo=arquivo):

                self.assertTrue(
                    caminho.is_file(),
                    f"Arquivo ausente: {arquivo}"
                )

                self.assertGreater(
                    caminho.stat().st_size,
                    0,
                    f"Arquivo vazio: {arquivo}"
                )


    # Teste 9 - Cabeçalho da skill
    def test_cabecalho_skill(self):

        caminho = RAIZ / SKILL

        conteudo = caminho.read_text(
            encoding="utf-8-sig"
        )

        self.assertTrue(
            conteudo.startswith("---")
        )

        cabecalho = conteudo.split("---", 2)[1]

        self.assertIn(
            "name: vulnerability-analysis",
            cabecalho
        )

        self.assertRegex(
            cabecalho,
            r"(?m)^description: +\S.+$"
        )


    # Teste 10 - Registro da skill
    def test_registro_skill(self):

        for arquivo in ["AGENTS.md", "README.md"]:

            conteudo = (RAIZ / arquivo).read_text(
                encoding="utf-8-sig"
            )

            registros = [
                linha
                for linha in conteudo.splitlines()
                if linha.startswith("|")
                and SKILL in linha
                and linha.count("|") == 4
            ]

            self.assertEqual(
                len(registros),
                1,
                arquivo
            )


if __name__ == "__main__":

    unittest.main()