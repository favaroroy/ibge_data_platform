import os
import logging
from pathlib import Path
import psycopg
from dotenv import load_dotenv


logger = logging.getLogger(__name__)


# ibge_data_platform/
RAIZ_PROJETO = Path(__file__).resolve().parent.parent

CAMINHO_ENV = RAIZ_PROJETO / ".env"


# Carrega explicitamente ESTE arquivo .env
# override=True força o .env a substituir variáveis antigas do terminal
env_carregado = load_dotenv(
    dotenv_path=CAMINHO_ENV,
    override=True
)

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
        logger.error(f"Variáveis ausentes no .env: {faltando}")

        raise RuntimeError(f"Variáveis ausentes no .env: {faltando}")

    conexao = psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    logger.info("Conexão com PostgreSQL estabelecida com sucesso.")

    return conexao