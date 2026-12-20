import hashlib
import hmac
import secrets
import sqlite3

from contextlib import closing
from getpass import getpass


ITERACOES = 600_000


# Criação do banco de dados
def criar_banco():

    banco = sqlite3.connect(":memory:")

    banco.execute("""
        CREATE TABLE usuarios (
            nome TEXT PRIMARY KEY NOT NULL,
            sal BLOB NOT NULL,
            resumo BLOB NOT NULL
        )
    """)

    return banco


# Proteção da senha
def derivar(senha, sal):

    return hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        sal,
        ITERACOES
    )


# Cadastro de usuário
def cadastrar(banco, nome, senha):

    if not nome.strip() or not senha:
        raise ValueError(
            "Preencha o nome e a senha de teste."
        )

    sal = secrets.token_bytes(16)

    resumo = derivar(senha, sal)

    with banco:

        banco.execute(
            """
            INSERT INTO usuarios (nome, sal, resumo)
            VALUES (?, ?, ?)
            """,
            (nome, sal, resumo)
        )


# Autenticação do usuário
def autenticar(banco, nome, senha):

    registro = banco.execute(
        "SELECT sal, resumo FROM usuarios WHERE nome = ?",
        (nome,)
    ).fetchone()

    if registro:
        sal, esperado = registro
    else:
        sal, esperado = bytes(16), bytes(32)

    calculado = derivar(senha, sal)

    confere = hmac.compare_digest(
        calculado,
        esperado
    )

    return registro is not None and confere


# Programa principal
def main():

    print("=" * 45)
    print("      SISTEMA DE LOGIN SEGURO")
    print("         DIO AGENT APPSEC")
    print("=" * 45)

    print("\nUtilize apenas dados fictícios.")

    with closing(criar_banco()) as banco:

        print("\n--- CADASTRO ---")

        nome = input("Digite seu usuário: ")

        senha = getpass("Digite sua senha: ")

        try:

            cadastrar(banco, nome, senha)

            print("\nUsuário cadastrado com sucesso!")

        except ValueError as erro:

            print(erro)
            return

        print("\n--- LOGIN ---")

        usuario = input("Usuário: ")

        tentativa = getpass("Senha: ")

        if autenticar(banco, usuario, tentativa):

            print("\nLogin autorizado!")

        else:

            print("\nUsuário ou senha inválidos.")


if __name__ == "__main__":
    main()

