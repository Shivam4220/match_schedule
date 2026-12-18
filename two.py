import requests
from datetime import date
API_KEY = "f61aef95-3522-4384-ba7f-0e793f058f32"
url = "https://api.cricapi.com/v1/matches"

response = requests.get(url, params={"apikey": API_KEY, "offset": 0})
data = response.json()

# print(data["status"])
# print(data["info"])
# print(data["data"][0])    # the first match, so you can see its real keys

# first = data["data"][0]
# print(first.keys())          # all the labels this match has
# print(len(data["data"]))     # how many matches came back

# for d in data["data"]:
#     print(d.get("date"), d.get("name"))

matches=data["data"]

def show_schedule(team):
    schedule=[]
    for d in matches:
        if d.get("date") is None:
            continue
        if d.get("date") < str(date.today()):
            continue
        teams_lower = [t.lower() for t in d.get("teams", [])]
        if team.lower() in teams_lower:
            schedule.append(d)
    schedule.sort(key=lambda d: d["date"])
    return schedule

result=show_schedule("thailand")

for r in result:
    print(r["name"],r["date"],r["venue"])