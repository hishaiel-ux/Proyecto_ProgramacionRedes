import json

def calculadora (operacion_json):
    operacionx=json.loads(operacion_json)
    
    if [operacion] == "suma":
        parametros = operacion_json ["operadores"]
        s=0;
        for paremetros in paremetros:
            s = s + parametros
        resultado = {
            "resultado" : s
        }
        return json.dumps(resultado)

        
    if [operacion] == "resta":
        resultado = {
            "resultado" : -6
        }   

    if [operacion] == "multiplicacion":
        resultado = {
            "resultado" : 30
        } 
    
operacion_str = "{ \"operacion\": \"suma\":\"operadores\":[2,3,5]}"

operacion = {"operacion":"suma",
             "operadores":"2,3,5"}

operacion_json = json.loads(operacion_str)

operacion_json = json.dumps(operacion)
print(calculadora(operacion_json))

print(calculadora(operacion_str))


