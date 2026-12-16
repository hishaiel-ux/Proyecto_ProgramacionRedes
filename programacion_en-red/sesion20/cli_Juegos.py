import requests

miurl = "http://127.0.0.1:5000/juego"

consulta = requests.get(miurl, timeout=5)
print(f"Codigo de error: {consulta.status_code}")
print (consulta.json())