# Monitor de disponibilidad.
# Si un equipo deja de reportar, el servidor lo revisa:
#   - responde a ping o a alguno de sus puertos TCP -> DESCONECTADO (+ 30 s de espera)
#   - no responde a nada                             -> CAIDO
import os
import socket
import threading
import time

import datos


def hacer_ping(ip):
    resultado = os.system(f"ping -c 1 -W 1 {ip} > /dev/null 2>&1")
    return resultado == 0          # 0 significa que el equipo respondió


def puerto_abierto(ip, puerto):
    prueba = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    prueba.settimeout(1)
    resultado = prueba.connect_ex((ip, puerto))   # 0 si se pudo conectar
    prueba.close()
    return resultado == 0


def revisar_equipo(nombre, ip, servicios):
    responde_ping = hacer_ping(ip)
    responde_tcp = False
    for servicio in servicios:
        if puerto_abierto(ip, servicio["puerto"]):
            responde_tcp = True

    with datos.candado:
        if datos.maquinas[nombre]["estado"] != "REVISANDO":
            return                 # mandó un reporte mientras se revisaba
        if responde_ping or responde_tcp:
            datos.maquinas[nombre]["estado"] = "DESCONECTADO"
            datos.penalizaciones[ip] = {"hasta": time.time() + datos.PENALIZACION, "avisado": False}
        else:
            datos.maquinas[nombre]["estado"] = "CAIDO"
        nuevo_estado = datos.maquinas[nombre]["estado"]
        datos.guardar()

    datos.registrar_evento(nombre, ip, nuevo_estado, f"ping={responde_ping} tcp={responde_tcp}")


def vigilar():
    while True:
        time.sleep(5)
        with datos.candado:
            for nombre in datos.maquinas:
                maquina = datos.maquinas[nombre]
                sin_reportar = time.time() - maquina["ultimo_segundos"]
                limite = datos.TOLERANCIA * maquina["intervalo"]
                if maquina["estado"] == "ACTIVO" and sin_reportar > limite:
                    maquina["estado"] = "REVISANDO"
                    # cada equipo se revisa en su propio hilo, al mismo tiempo que los demás
                    hilo = threading.Thread(target=revisar_equipo,
                                            args=(nombre, maquina["ip"], maquina["servicios"]),
                                            daemon=True)
                    hilo.start()
