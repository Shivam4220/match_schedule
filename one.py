# teams=["india","pakistan","australia","uae"]
# teams.append["england"]
# print(len(teams))
# teams.remove("uae")
# for d in teams:
#     print(d)

# match={
#     "team1" : "india",
#     "team2" : "australia",
#     "venue" : "sydney",
#     "date" : "20-12-26"
# }
# print(match["venue"])
# match["venue"]="adelaide"
# match["time"]="14:00"
# for key,value in match.items():
#     print(key,"->",value)


matches=[
    {"team1": "india","team2": "australia","venue": "sydney","date": "2026-12-18"},
    {"team1": "india","team2": "south africa","venue": "adelaide","date": "2026-12-21"},
    {"team1": "pakistan","team2": "sri lanka","venue": "lahore","date": "2026-12-23"}
]
# for d in matches:
#     print(d["date"])

# print(matches[1]["venue"])

team="india"
for d in matches:
    if team == d["team1"] or team == d["team2"]:
        print(d["team1"], "vs",d["team2"],"at", d["venue"],"on",d["date"])

