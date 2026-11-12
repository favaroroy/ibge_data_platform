import pandas as pd


def transformar_estados(dados):

    df = pd.DataFrame(dados)

    df = df[
        [
            "id",
            "sigla",
            "nome"
        ]
    ]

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

    return df