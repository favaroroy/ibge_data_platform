import logging
import pandas as pd


logger = logging.getLogger(__name__)


def transformar_estados(dados):

    df = pd.DataFrame(dados)

    df = df[
        [
            "id",
            "sigla",
            "nome"
        ]
    ]

    logger.info(f"{len(df)} estados transformados com sucesso.")

    return df


def transformar_municipios(dados):

    df = pd.json_normalize(dados)

    df = df[
        [
            "id",
            "nome",
            "microrregiao.mesorregiao.UF.id",
            "regiao-imediata.regiao-intermediaria.UF.id"
        ]
    ]

    df["estado_id"] = (
        df["microrregiao.mesorregiao.UF.id"]
        .fillna(
            df["regiao-imediata.regiao-intermediaria.UF.id"]
        )
    )

    df = df[
        [
            "id",
            "nome",
            "estado_id"
        ]
    ]

    df["id"] = df["id"].astype("Int64")
    df["estado_id"] = df["estado_id"].astype("Int64")

    logger.info(f"{len(df)} municípios transformados com sucesso.")

    return df