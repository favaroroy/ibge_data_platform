
from src.extract import buscar_estados
from src.extract import buscar_estados, buscar_municipios
from src.storage import salvar_json, salvar_json_processado
from src.transform import transformar_estados
from src.transform import transformar_estados, transformar_municipios
from src.load import (criar_tabela_estados,carregar_estados,criar_tabela_municipios,carregar_municipios)

import logging
from pathlib import Path

RAIZ_PROJETO = Path(__file__).resolve().parent
PASTA_LOGS = Path("logs")
PASTA_LOGS.mkdir(exist_ok=True)
CAMINHO_LOG = PASTA_LOGS / "pipeline.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler(CAMINHO_LOG,encoding="utf-8")
    ]
)

logger = logging.getLogger(__name__)

logger.info("Pipeline iniciada.")

def main():
    # =========================
    # ESTADOS
    # =========================

    estados = buscar_estados()

    if estados is None:
        print("Pipeline interrompido.")
        return

    print(f"Estados recebidos: {len(estados)}")

    salvar_json(
        estados,
        "estados.json"
    )

    df_estados = transformar_estados(estados)

    salvar_json_processado(
        df_estados,
        "estados_processados.json"
    )

    criar_tabela_estados()

    carregar_estados(df_estados)


    # =========================
    # MUNICÍPIOS
    # =========================

    municipios = buscar_municipios()

    if municipios is None:
        print("Falha ao buscar municípios.")
        return

    print(f"Municípios recebidos: {len(municipios)}")

    salvar_json(
        municipios,
        "municipios.json"
    )

    df_municipios = transformar_municipios(municipios)

    print(df_municipios.head())

    salvar_json_processado(
        df_municipios,
        "municipios_processados.json"
    )

    criar_tabela_municipios()

    carregar_municipios(df_municipios)

    print("Pipeline concluído com sucesso.")


if __name__ == "__main__":
    main()
logger.info("Pipeline concluída com sucesso.")