import requests

def buscar_estados():
    url ="https://servicodados.ibge.gov.br/api/v1/localidades/estados"

    try:
        response = requests.get(
            url,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:
        print("Erro: o IBGE demorou demais para responder.")

    except requests.exceptions.ConnectionError:
        print("Erro: não foi possível conectar ao IBGE.")

    except requests.exceptions.HTTPError as erro:
        print(f"Erro HTTP: {erro}")

    except requests.exceptions.RequestException as erro:
        print(f"Erro inesperado na requisição: {erro}")

    return None

def buscar_municipios():

    url = "https://servicodados.ibge.gov.br/api/v1/localidades/municipios"

    try:
        response = requests.get(
            url,
            timeout=30
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:
        print("Erro: o IBGE demorou demais para responder.")

    except requests.exceptions.ConnectionError:
        print("Erro: não foi possível conectar ao IBGE.")

    except requests.exceptions.HTTPError as erro:
        print(f"Erro HTTP: {erro}")

    except requests.exceptions.RequestException as erro:
        print(f"Erro inesperado na requisição: {erro}")

    return None