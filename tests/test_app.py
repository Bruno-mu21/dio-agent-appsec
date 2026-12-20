import sqlite3
import unittest

from unittest.mock import Mock

from app import criar_banco
from app import cadastrar
from app import autenticar


class TestLogin(unittest.TestCase):

    def setUp(self):

        self.banco = criar_banco()

        self.addCleanup(self.banco.close)

        self.nome = "Lia D'Ávila"

        self.senha = "TesteLocal2026"

        cadastrar(
            self.banco,
            self.nome,
            self.senha
        )


    # Teste 1 - Login válido
    def test_login_valido(self):

        resultado = autenticar(
            self.banco,
            self.nome,
            self.senha
        )

        self.assertTrue(resultado)


    # Teste 2 - Senha incorreta
    def test_senha_incorreta(self):

        resultado = autenticar(
            self.banco,
            self.nome,
            "OutraSenhaLocal"
        )

        self.assertFalse(resultado)


    # Teste 3 - Usuário inexistente
    def test_usuario_inexistente(self):

        resultado = autenticar(
            self.banco,
            "UsuarioInexistente",
            self.senha
        )

        self.assertFalse(resultado)


    # Teste 4 - Consulta parametrizada
    def test_consulta_parametrizada(self):

        observado = Mock(wraps=self.banco)

        resultado = autenticar(
            observado,
            self.nome,
            self.senha
        )

        self.assertTrue(resultado)

        observado.execute.assert_called_once_with(
            "SELECT sal, resumo FROM usuarios WHERE nome = ?",
            (self.nome,)
        )


    # Teste 5 - Campos vazios
    def test_campos_vazios(self):

        with self.assertRaises(ValueError):

            cadastrar(
                self.banco,
                "",
                "TesteLocal"
            )

        with self.assertRaises(ValueError):

            cadastrar(
                self.banco,
                "Maria",
                ""
            )


    # Teste 6 - Usuário duplicado
    def test_usuario_duplicado(self):

        with self.assertRaises(
            sqlite3.IntegrityError
        ):

            cadastrar(
                self.banco,
                self.nome,
                "OutraSenha"
            )


    # Teste 7 - Sais diferentes
    def test_sais_diferentes(self):

        cadastrar(
            self.banco,
            "Joana",
            self.senha
        )

        registros = self.banco.execute(
            "SELECT sal, resumo FROM usuarios"
        ).fetchall()

        primeiro = registros[0]

        segundo = registros[1]

        self.assertNotEqual(
            primeiro[0],
            segundo[0]
        )

        self.assertNotEqual(
            primeiro[1],
            segundo[1]
        )


if __name__ == "__main__":

    unittest.main()