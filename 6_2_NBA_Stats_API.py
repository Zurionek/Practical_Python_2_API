from balldontlie import BalldontlieAPI
import requests

api = BalldontlieAPI(api_key="665f3745-e2ca-4c5a-89b1-b9648c61b24f")
headers = {"Authorization":"665f3745-e2ca-4c5a-89b1-b9648c61b24f"}

def return_team(team_input):
    response = requests.get("https://api.balldontlie.io/v1/teams", headers=headers)
    output = response.json()
    found = False
    for team in output['data']:
        if team_input.lower() in team['full_name'].lower():
            print(f"Full Name: {team['full_name']}({team['abbreviation']})")
            print(f"Team plays in {team['division']} division"
                  f" in {team['conference']}ern conference")
            print(f"Home city: {team['city']}")
            found = True
    if not found:
        print("Team not found")

def return_player(player_input):
    response = requests.get("https://api.balldontlie.io/v1/players",params={"search": player_input},headers=headers)
    output = response.json()
    found = False
    for player in output['data']:
        full_name = f"{player['first_name']} {player['last_name']}"
        if player_input.lower() in full_name.lower() or player_input.lower() in player["last_name"].lower():
            print(f"Full name: {full_name}")
            print(f"Nationality: {player.get('country', 'Unknown')}")
            print(f"College: {player.get('college', 'Unknown')}")
            print(
                f"Picked in {player.get('draft_year', 'N/A')} draft with number {player.get('draft_number', 'N/A')}"
                f" - round {player.get('draft_round', 'N/A')}")
            print(
                f"Plays with number {player.get('jersey_number', 'N/A')} on {player.get('position', 'N/A')} position in "
                f"{player['team']['full_name']}")
            print("------------------------------------------------------------------------------------\n")
            found = True
    if not found:
        print("Player not found.")

answer = input("What are you looking for in NBA Database? A Team or a Player info? > ")

if "team" in answer.lower():
    team_input = input("What team are you looking for? >")
    print("\n")
    return_team(team_input)

elif "player" in answer.lower():
    player_input = input("What player are you looking for? >")
    print("\n")
    return_player(player_input)


