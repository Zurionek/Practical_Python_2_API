import requests

START_URL = "https://py10-day2-577570284557.europe-west1.run.app/ex3"

def crawl(url):
    headers = {}          # tu będziemy na bieżąco trzymać sekret-nagłówek

    while True:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()          # szybciej wykryje 4xx / 5xx
        data = response.json()
        print(data)

        # 1. Czy backend dał nam flagę?
        if "flag" in data:
            print("We have captured the flag! ->", data["flag"])
            break

        # 2. Czy przekazał nowe dane do nagłówka?
        header_name  = "X-Secret"
        secret_value = data.get("next_secret")
        if header_name and secret_value:
            headers = {header_name: secret_value}


if __name__ == "__main__":
    crawl(START_URL)
