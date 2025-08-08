import requests
import json

BASE_URL = "https://www.amiiboapi.com/api/amiibo/?character="

def find_amiibo():
    name = input("What amiibo character are you looking for? > ")
    final_url = f"{BASE_URL}{name}"
    response = requests.get(final_url, timeout = 10)
    data = response.json()

    amiibo_json_list = [pack for pack in data['amiibo']]
    print("\n")

    print(f"The Amiibo Character you choose: {name.upper()}\n")
    for i in range(len(amiibo_json_list)):
        print(f"Character available in Game Serie: {amiibo_json_list[i]['gameSeries']}")
        print(f"Character available in Amiibo Serie \033[3m{amiibo_json_list[i]['amiiboSeries']}\033[0m "
              f"as \033[1m{amiibo_json_list[i]['character']}\033[0m")
        print(f"Official name of this Amiibo: {amiibo_json_list[i]['name']}")
        print(f"Amiibo has been released in Europe as a {amiibo_json_list[i]['type']} on "
              f"{amiibo_json_list[i]['release']['eu']}")
        print(f"Preview of the Amiibo: {amiibo_json_list[i]['image']}")
        print("--------------------------------------------------------------------------------------------\n")

    print(f"Total number of Amiibos available for {name} = {len(amiibo_json_list)}")


if __name__ == "__main__":
    find_amiibo()
