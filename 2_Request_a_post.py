import requests

START_URL = "https://py10-day2-577570284557.europe-west1.run.app/ex2"
MESSAGE = {} #what to be sent in post message

def crawl_post(url: str, message: dict):
    while True:
        response = requests.post(url,message,timeout=10)
        response.raise_for_status() #Check if HTTP response in range 2xx

        data: dict = response.json()
        print("Response:", data)

        if "flag" in data:
            print("We have captured the flag!")
            break

        message = data.get("next_secret")

if __name__ == "__main__":
    crawl_post(START_URL, MESSAGE)
