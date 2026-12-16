# Datos compartidos por todos los hilos del servidor.
# Siempre que se lea o modifique "maquinas" o "penalizaciones" se usa el candado.
import json
import os
import threading
import time

PUERTO_AGENTES = 9000
PUERTO_API = 5000
TOLERANCIA = 3       # intervalos sin reporte antes de revisar al equipo
PENALIZACION = 30    # segundos de bloqueo para un equipo DESCONECTADO

candado = threading.Lock()

# "cliente01": {"ip": ..., "so": ..., "estado": ..., "servicios": [...], ...}
maquinas = {}

# "192.168.56.12": {"hasta": hora_en_segundos, "avisado": False}
penalizaciones = {}

eventos = []

# Los archivos se guardan junto a este código, se ejecute desde donde se ejecute
CARPETA = os.path.dirname(os.path.abspath(__file__))


def hora():
    return time.strftime("%Y-%m-%d %H:%M:%S")


def registrar_evento(nombre, ip, evento, detalle):
    texto = f"[{hora()}] {evento} {nombre} ({ip}) {detalle}"
    print(texto, flush=True)
    eventos.append(texto)
    with open(os.path.join(CARPETA, "eventos.log"), "a") as archivo:
        archivo.write(texto + "\n")


def guardar():
    # Llamar con el candado tomado
    with open(os.path.join(CARPETA, "maquinas.json"), "w") as archivo:
        json.dump(maquinas, archivo, indent=4)
