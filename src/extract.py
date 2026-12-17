import logging
import requests


logger = logging.getLogger(__name__)


def buscar_estados():

    url = "https://servicodados.ibge.gov.br/api/v1/localidades/estados"

    try:
        logger.info("Iniciando extração de estados.")

        response = requests.get(
            url,
            timeout=10
        )

        response.raise_for_status()

        logger.info("Extração de estados concluída.")

        return response.json()

    except requests.exceptions.Timeout:
        logger.error("O IBGE demorou demais para responder.")

    except requests.exceptions.ConnectionError:
        logger.error("Não foi possível conectar ao IBGE.")

    except requests.exceptions.HTTPError as erro:
        logger.error(f"Erro HTTP: {erro}")

    except requests.exceptions.RequestException as erro:
        logger.error(f"Erro inesperado na requisição: {erro}")

    return None


def buscar_municipios():

    url = "https://servicodados.ibge.gov.br/api/v1/localidades/municipios"

    try:
        logger.info("Iniciando extração de municípios.")

        response = requests.get(
            url,
            timeout=30
        )

        response.raise_for_status()

        logger.info("Extração de municípios concluída.")

        return response.json()

    except requests.exceptions.Timeout:
        logger.error("O IBGE demorou demais para responder.")

    except requests.exceptions.ConnectionError:
        logger.error("Não foi possível conectar ao IBGE.")

    except requests.exceptions.HTTPError as erro:
        logger.error(f"Erro HTTP: {erro}")

    except requests.exceptions.RequestException as erro:
        logger.error(f"Erro inesperado na requisição: {erro}")

    return None