import json

with open('archivo.json','r', encoding='utf-8') as archivo:
    diccionario = json.load(archivo)
    

for objeto in diccionario:
    print (f'{objeto}''\n')