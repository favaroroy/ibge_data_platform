from src.extract import buscar_estados
from src.storage import salvar_json, salvar_json_processado
from src.transform import transformar_estados


def main():

    dados = buscar_estados()

    if dados is None:
        print("Pipeline interrompido.")
        return

    print(f"Estados recebidos: {len(dados)}")

    salvar_json(
        dados,
        "estados.json"
    )

    df_estados = transformar_estados(dados)

    print(df_estados)

    salvar_json_processado(
        df_estados,
        "estados_processados.json"
    )


if __name__ == "__main__":
    main()