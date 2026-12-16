# Pruebas que se lanzan desde el equipo anfitrión con el servidor encendido.
# El anfitrión (192.168.56.1) está FUERA del rango, así que sus reportes se rechazan con E03.
import json
import socket
import threading
import time

import requests

SERVIDOR = "192.168.56.1"
PUERTO = 9000


def enviar_texto(texto):
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    cliente.connect((SERVIDOR, PUERTO))
    cliente.sendall(texto.encode("utf-8"))
    respuesta = cliente.recv(1024).decode("utf-8")
    cliente.close()
    return respuesta


def reporte_falso(nombre):
    return json.dumps({"tipo": "REPORTE", "nombre": nombre, "so": "prueba",
                       "intervalo": 10, "servicios": []}) + "\n"


print("Fecha:", time.strftime("%Y-%m-%d %H:%M:%S"))

# Prueba 1: 10 clientes al mismo tiempo; todos deben recibir respuesta
respuestas = []


def cliente_simultaneo(numero):
    respuestas.append(enviar_texto(reporte_falso(f"falso{numero}")))


hilos = []
for numero in range(10):
    hilo = threading.Thread(target=cliente_simultaneo, args=(numero,))
    hilos.append(hilo)
    hilo.start()
for hilo in hilos:
    hilo.join()
print("1. Concurrencia:", len(respuestas), "de 10 clientes recibieron respuesta")

# Prueba 2: IP fuera de rango (el anfitrión es .1)
print("2. IP fuera de rango:", enviar_texto(reporte_falso("anfitrion")).strip())

# Prueba 3: mensaje que no es JSON
print("3. Mensaje inválido:", enviar_texto("hola servidor\n").strip())

# Prueba 4: desconexión a mitad del mensaje y el servidor sigue funcionando
cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect((SERVIDOR, PUERTO))
cliente.sendall(b'{"tipo": "REPORTE", "nom')
cliente.close()
time.sleep(0.5)
print("4. Tras una desconexión a medias, el servidor responde:",
      enviar_texto("hola\n").strip())

# Prueba 5: API REST
respuesta = requests.get(f"http://{SERVIDOR}:5000/api/maquinas", timeout=5)
print("5. API REST:", respuesta.status_code, "-", len(respuesta.json()), "máquinas registradas")
