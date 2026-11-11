from src.extract import buscar_estados
from src.storage import salvar_json, salvar_json_processado
from src.transform import transformar_estados
from src.load import criar_tabela_estados, carregar_estados


def main():

    # EXTRAÇÃO
    dados = buscar_estados()

    if dados is None:
        print("Pipeline interrompido.")
        return

    print(f"Estados recebidos: {len(dados)}")

    # RAW
    salvar_json(
        dados,
        "estados.json"
    )

    # TRANSFORMAÇÃO
    df_estados = transformar_estados(dados)

    # PROCESSED
    salvar_json_processado(
        df_estados,
        "estados_processados.json"
    )

    # BANCO
    criar_tabela_estados()

    carregar_estados(df_estados)

    print("Pipeline concluído com sucesso.")


if __name__ == "__main__":
    main()