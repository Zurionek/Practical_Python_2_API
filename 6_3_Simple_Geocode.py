import requests

base_url = "https://geocoding-api.open-meteo.com/v1/search?name="

def return_lat_long(place):
    response = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={place}")
    output = response.json()
    if 'results' in output:
        for location in output['results']:
            if place.lower() in location['name'].lower():
                print(f"Name: {location['name']}")
                print(f"Latitude: {location['latitude']}")
                print(f"Longitude: {location['longitude']}")
                print(f"Country: {location['country']}")
                print(f"Country code: {location['country_code']}")
                print(f"Voivodship/Region: {location['admin1']}")
                print(f"Population: {location.get('population','N/A')}")
                print("---------------------------------------------------------\n")
    else:
        print("No result for such place")

place = input("For which place are you looking for lat & long?>\n")
return_lat_long(place)