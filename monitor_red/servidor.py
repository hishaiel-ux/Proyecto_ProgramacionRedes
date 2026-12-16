# Servidor central: recibe los reportes de los agentes por TCP.
# Se ejecuta en el equipo anfitrión (192.168.56.1):  python servidor.py
import json
import socket
import threading
import time

import api
import datos
import monitor

HOST = "0.0.0.0"


def recibir_linea(conexion):
    # TCP es un flujo de bytes: se junta todo hasta encontrar el salto de línea
    pendientes = b""
    while b"\n" not in pendientes:
        datos_recibidos = conexion.recv(1024)
        if datos_recibidos == b"":
            return ""          # el agente cerró la conexión a medio mensaje
        pendientes = pendientes + datos_recibidos
    mensaje, resto = pendientes.split(b"\n", 1)
    return mensaje.decode("utf-8")


def enviar(conexion, respuesta):
    conexion.sendall((json.dumps(respuesta, ensure_ascii=False) + "\n").encode("utf-8"))


def ip_valida(ip):
    # Rango autorizado: 192.168.56.11 a 192.168.56.30
    partes = ip.split(".")
    if partes[0] != "192" or partes[1] != "168" or partes[2] != "56":
        return False
    return 11 <= int(partes[3]) <= 30


def registrar_reporte(reporte, ip):
    nombre = reporte["nombre"]
    with datos.candado:
        if nombre in datos.maquinas:
            estado_anterior = datos.maquinas[nombre]["estado"]
        else:
            estado_anterior = "NUEVO"
        datos.maquinas[nombre] = {
            "nombre": nombre,
            "ip": ip,
            "so": reporte["so"],
            "intervalo": reporte["intervalo"],
            "servicios": reporte["servicios"],
            "estado": "ACTIVO",
            "ultimo_reporte": datos.hora(),
            "ultimo_segundos": time.time(),
        }
        datos.guardar()

    if estado_anterior == "NUEVO":
        datos.registrar_evento(nombre, ip, "ALTA", f"{len(reporte['servicios'])} servicios")
    elif estado_anterior != "ACTIVO":
        datos.registrar_evento(nombre, ip, "RECUPERADO", f"antes estaba {estado_anterior}")


def revisar_penalizacion(ip):
    # Devuelve: "LIBRE", "AVISAR" (primer intento) o "IGNORAR" (intentos siguientes)
    with datos.candado:
        if ip not in datos.penalizaciones:
            return "LIBRE"
        penalizacion = datos.penalizaciones[ip]
        if time.time() >= penalizacion["hasta"]:
            del datos.penalizaciones[ip]      # ya pasaron los 30 segundos
            return "LIBRE"
        if penalizacion["avisado"]:
            return "IGNORAR"
        penalizacion["avisado"] = True
        return "AVISAR"


def atender_agente(conexion, direccion):
    ip = direccion[0]          # la IP real de quien se conecta
    with conexion:
        situacion = revisar_penalizacion(ip)
        if situacion == "IGNORAR":
            datos.registrar_evento("-", ip, "RECHAZADO",
                                   "sigue en tiempo de espera")
            return             # se cierra sin responder

        texto = recibir_linea(conexion)
        if texto == "":
            datos.registrar_evento("-", ip, "ERROR",
                                   "desconexión a mitad del mensaje")
            return

        if situacion == "AVISAR":
            restante = int(datos.penalizaciones[ip]["hasta"] - time.time())
            enviar(conexion, {"estado": "ESPERA", "codigo": "E06",
                              "mensaje": f"Equipo desconectado. Hay un tiempo "
                                         f"de espera de {restante} s antes de "
                                         f"volver a aceptar reportes."})
            datos.registrar_evento("-", ip, "ESPERA", f"restan {restante} s")
            return

        try:
            reporte = json.loads(texto)
        except json.JSONDecodeError:
            enviar(conexion, {"estado": "ERROR", "codigo": "E01",
                              "mensaje": "El mensaje no es JSON"})
            datos.registrar_evento("-", ip, "ERROR", "mensaje que no es JSON")
            return

        if not ip_valida(ip):
            enviar(conexion, {"estado": "ERROR", "codigo": "E03",
                              "mensaje": f"La IP {ip} está fuera del rango autorizado"})
            datos.registrar_evento(reporte.get("nombre", "-"), ip, "RECHAZADO",
                                   "IP fuera de rango")
            return

        registrar_reporte(reporte, ip)
        enviar(conexion, {"estado": "OK", "codigo": "R00",
                          "mensaje": "Reporte registrado"})


def escuchar_agentes():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((HOST, datos.PUERTO_AGENTES))
    servidor.listen(10)
    print("Servidor escuchando agentes en el puerto", datos.PUERTO_AGENTES)
    while True:
        conexion, direccion = servidor.accept()
        hilo = threading.Thread(target=atender_agente, args=(conexion, direccion), daemon=True)
        hilo.start()


# Programa principal: el monitor y la API corren en sus propios hilos
# y el hilo principal escucha a los agentes. La ventana es otro programa (tabla.py).
threading.Thread(target=monitor.vigilar, daemon=True).start()
threading.Thread(target=api.iniciar, daemon=True).start()
print("API REST en el puerto", datos.PUERTO_API)
escuchar_agentes()
