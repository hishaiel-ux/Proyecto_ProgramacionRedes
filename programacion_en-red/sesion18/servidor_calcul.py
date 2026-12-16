import json 
import threading
import socket

def atender_cliente (conexion, direcccion):
    with conexion:
        datos = conexion.recv(1024)
        if datos:
            operacion_json = datos.decode("UTF-8")
            respuesta_json = calculador (operacion_json)
            respuesta_bytes = respuesta_json.encode("UTF-8")
            conexion.sendall(respuesta_bytes)


def calculador(operacion_json) :  #### Parámetro operacion_json es una cadena json
    operacionx = json.loads(operacion_json)
    if(operacionx["operacion"] == "suma") :
        parametros = operacionx["operadores"]
        s = 0;
        for parametro in parametros :
            s = s + parametro
        # Regreso el json de la operacion
        resultado = {
            "resultado" :s
        }
        j_resultado = json.dumps(resultado)
        #print(j_resultado)
        return j_resultado                                                                                      

HOST, PUERTO = '0.0.0.0', 5001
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

hilos=[]
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
    servidor.bind((HOST, PUERTO))
    servidor.listen()

    print("servidor listo")
    while True:
        conexion, direccion, = servidor.accept()# Cada vez que exista un cliente 
        hilo = threading.Thread( target=atender_cliente, args=(conexion, direccion))
        hilo.start()                                                                                                                                                                            
