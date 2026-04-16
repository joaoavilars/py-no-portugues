#!/home/joao/Projetos/python/no/.venv/bin/python3
import requests
from deep_translator import GoogleTranslator

def main():
    url = "https://naas.isalman.dev/no"

    try:
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()
        reason = data.get("reason")

        if not reason:
            print("Não foi possível encontrar a chave 'reason' na resposta da API.")
            return

        translated = GoogleTranslator(source='auto', target='pt').translate(reason)
        print(translated)

    except requests.exceptions.RequestException as e:
        print(f"Erro ao fazer a requisição: {e}")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")

if __name__ == "__main__":
    main()
