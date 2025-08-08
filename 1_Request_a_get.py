import requests

START_URL = "https://py10-day2-577570284557.europe-west1.run.app/ex1"

def crawl(url):
    while True:
        response = requests.get(url, timeout = 10)
        data = response.json()

        print(data)

        if "flag" in data:
            print("We have captured the flag!")

        next_url = data.get("next_url")

        if not next_url:
            print("There is no more URLs to open")
            break

        url = next_url


if __name__ == "__main__":
    crawl(START_URL)