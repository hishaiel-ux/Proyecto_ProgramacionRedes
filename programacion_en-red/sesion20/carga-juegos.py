import json 

with open ("games.json", "r", encoding="utf-8") as archivo:
        games = json.load(archivo)
        games_json = json.dumps(games)

print(type(games))
print(type(games_json))

for game in games:
    #print (game)
    #print (type(game)
    print (f'Titulo: {game["title"]} Desarrollador {game["developer"]}' )