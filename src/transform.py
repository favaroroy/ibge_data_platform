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