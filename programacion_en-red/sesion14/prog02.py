import csv

with open ("base_datos.csv", "r", encoding="UTF-8", newline="") as archivo:
    bd = csv.DictReader(archivo)
    for datos in bd:
        print(datos.get("serie"))