import pandas as pd
import requests


BASE_URL = "https://fakestoreapi.com"

def extract_product() -> None:
    try:
        url = f"{BASE_URL}/products"
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()
        product_df = pd.DataFrame(data)
        return product_df

    except requests.exceptions.Timeout:
        print("- A API demorou mais que o esperado para responder.")
    except requests.exceptions.ConnectionError:
        print("- falha de DNS, sem internet, host recusou conexão ou API fora do ar.")
    except requests.exceptions.HTTPError:
        print("- Erro na requisição do URL")


def extract_users() -> None:
    try:
        url = f"{BASE_URL}/users"
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()

        user_df = pd.DataFrame(data)
        return user_df

    except requests.exceptions.Timeout:
        print("- A API demorou mais que o esperado para responder.")
    except requests.exceptions.ConnectionError:
        print("- falha de DNS, sem internet, host recusou conexão ou API fora do ar.")
    except requests.exceptions.HTTPError:
        print("- Erro na requisição do URL")