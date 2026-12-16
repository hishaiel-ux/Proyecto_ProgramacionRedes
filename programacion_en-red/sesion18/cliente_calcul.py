import socket
import json


HOST, PUERTO ='192.168.10.136', 5001
operacion_str ='{ "operacion": "suma", "operadores": [2,3,5] }'



with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
    cliente.connect((HOST, PUERTO))


    enviar_bytes = operacion_str.encode("utf-8")
    cliente.sendall(enviar_bytes)

    respuesta_bytes = cliente.recv(1024)

    respuesta_json = respuesta_bytes.decode("utf-8")

    respuesta = json.loads(respuesta_json)
    print ("Resultado:", respuesta["resultado"])