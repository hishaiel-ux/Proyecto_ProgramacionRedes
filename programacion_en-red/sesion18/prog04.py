import json 

def calculador(operacion_json) :  #### Parámetro operacion_json es una cadena json
    operacionx = json.loads(operacion_json)
    if(operacionx["operacion"] == "suma") :
        parametros = operacionx["operadores"]
        s = 0;
        for parametro in parametros :
            s = s + parametro

        # Regreso el json de la operacion

        resultado = {
            "resultado" : s
        }
        return json.dumps(resultado)


operacion = { 
    "operacion":"suma",
    "operadores":[2,3,5]
}

# operacion_str = "{  \"operacion\": \"suma\", \"operadores\":[2,3,5]  }"
operacion_str ='{ "operacion": "suma", "operadores": [2,3,5] }'


# Convierte un diccionario a JSON

# operacion_json = json.dumps(operacion)
operacion_dict = json.loads(operacion_str) # Convierte la cadena json a diccionario
operacion_json = json.dumps(operacion_dict) # Convierto el diccionario a json 
print(calculador(operacion_json))

# Ojo operacion_str ya es una cadena json
print(calculador(operacion_str))
