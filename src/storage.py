import json
import logging
from pathlib import Path


logger = logging.getLogger(__name__)


# Caminho da raiz do projeto
RAIZ_PROJETO = Path(__file__).resolve().parent.parent


def salvar_json(dados, nome_arquivo):
    """
    Salva os dados brutos em data/raw.
    """

    pasta_raw = RAIZ_PROJETO / "data" / "raw"

    pasta_raw.mkdir(
        parents=True,
        exist_ok=True
    )

    caminho = pasta_raw / nome_arquivo

    with open(
        caminho,
        "w",
        encoding="utf-8"
    ) as arquivo:

        json.dump(
            dados,
            arquivo,
            ensure_ascii=False,
            indent=4
        )

    logger.info(f"RAW salvo em: {caminho}")


def salvar_json_processado(df, nome_arquivo):
    """
    Salva um DataFrame processado em data/processed no formato JSON.
    """

    pasta_processed = RAIZ_PROJETO / "data" / "processed"

    pasta_processed.mkdir(
        parents=True,
        exist_ok=True
    )

    caminho = pasta_processed / nome_arquivo

    df.to_json(
        caminho,
        orient="records",
        force_ascii=False,
        indent=4
    )

    logger.info(f"PROCESSED salvo em: {caminho}")