import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv


# ibge_data_platform/
RAIZ_PROJETO = Path(__file__).resolve().parent.parent

CAMINHO_ENV = RAIZ_PROJETO / ".env"


# Carrega explicitamente ESTE arquivo .env
# override=True força o .env a substituir variáveis antigas do terminal
env_carregado = load_dotenv(
    dotenv_path=CAMINHO_ENV,
    override=True
)


print("Arquivo .env:", CAMINHO_ENV)
print("Arquivo existe:", CAMINHO_ENV.exists())
print("dotenv carregado:", env_carregado)

print("HOST:", os.getenv("DB_HOST"))
print("PORT:", os.getenv("DB_PORT"))
print("DATABASE:", os.getenv("DB_NAME"))
print("USER:", os.getenv("DB_USER"))
print("PASSWORD carregada:", bool(os.getenv("DB_PASSWORD")))


def conectar_banco():

    variaveis_obrigatorias = [
        "DB_HOST",
        "DB_PORT",
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD"
    ]

    faltando = [
        variavel
        for variavel in variaveis_obrigatorias
        if not os.getenv(variavel)
    ]

    if faltando:
        raise RuntimeError(
            f"Variáveis ausentes no .env: {faltando}"
        )

    conexao = psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    return conexao