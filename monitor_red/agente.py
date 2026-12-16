# Agente: se ejecuta en cada máquina Debian y reporta al servidor cada 10 segundos.
#   python3 agente.py
import json
import platform
import socket
import time

import psutil

SERVIDOR = "192.168.56.1"
PUERTO = 9000
INTERVALO = 10


def recolectar_datos():
    return {
        "tipo": "REPORTE",
        "nombre": socket.gethostname(),
        "so": platform.system() + " " + platform.release(),
        "intervalo": INTERVALO,
    }


def detectar_servicios():
    # Puertos TCP en escucha (LISTEN) = servicios abiertos en el equipo
    puertos = []
    for conexion in psutil.net_connections(kind="tcp"):
        if conexion.status == "LISTEN" and conexion.laddr.port not in puertos:
            puertos.append(conexion.laddr.port)
    puertos.sort()

    servicios = []
    for puerto in puertos:
        try:
            nombre = socket.getservbyport(puerto, "tcp")    # 80 -> http, 22 -> ssh
        except OSError:
            nombre = "desconocido"
        servicios.append({"puerto": puerto, "nombre": nombre})
    return servicios


def enviar_reporte(reporte):
    try:
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        cliente.connect((SERVIDOR, PUERTO))
        cliente.sendall((json.dumps(reporte) + "\n").encode("utf-8"))
        respuesta = cliente.recv(1024).decode("utf-8")
        cliente.close()
    except OSError:
        return "Sin respuesta del servidor (apagado o en tiempo de espera)"
    if respuesta == "":
        return "El servidor cerró la conexión sin responder (tiempo de espera)"
    respuesta = json.loads(respuesta)
    return respuesta["estado"] + ": " + respuesta["mensaje"]


print("Agente iniciado. Servidor:", SERVIDOR)
while True:
    reporte = recolectar_datos()
    reporte["servicios"] = detectar_servicios()
    resultado = enviar_reporte(reporte)
    print(time.strftime("%H:%M:%S"), resultado)
    time.sleep(INTERVALO)
