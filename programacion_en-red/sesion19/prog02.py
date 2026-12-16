import requests
respuesta=requests.get(
    "https://www.freetogame.com/api/games?category=shooter",
    timeout=10

)

datos = respuesta.json()
print(datos)