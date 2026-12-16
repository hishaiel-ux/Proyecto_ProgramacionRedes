
import socket

# Inventario del Laboratorio de Redes
inventario = {}
siguiente_id = 1

HOST = "0.0.0.0"
PUERTO = 8000

# Función AGREGAR
def agregar(campos, siguiente_id):
    if len(campos) != 4:
        return "ERROR,E01", siguiente_id
    tipo = campos[1]
    serie = campos[2]
    estado = campos[3]
    if tipo not in ["SWITCH", "ROUTER", "ACCESS_POINT"]:
        return "ERROR,E01", siguiente_id
    if estado not in ["OPERACIONAL", "NO_OPERACIONAL"]:
        return "ERROR,E01", siguiente_id
    if serie == "":
        return "ERROR,E01", siguiente_id
    for equipo in inventario.values():
        if equipo["serie"] == serie:
            return "ERROR,E02", siguiente_id
    id_equipo = siguiente_id
    siguiente_id = siguiente_id + 1
    inventario[id_equipo] = {
        "tipo": tipo, "serie": serie, "estado": estado
    }
    return "OK," + str(id_equipo), siguiente_id

# Función CONSULTAR
def consultar(campos):
    if len(campos) != 2 or not campos[1].isdigit():
        return "ERROR,E01"
    id_equipo = int(campos[1])
    if id_equipo not in inventario:
        return "ERROR,E02"
    equipo = inventario[id_equipo]
    respuesta = ("OK," + str(id_equipo) + "," +
                 equipo["tipo"] + "," + equipo["serie"] +
                 "," + equipo["estado"])
    return respuesta

# Función BORRAR
def borrar(campos):
    if len(campos) != 2 or not campos[1].isdigit():
        return "ERROR,E01"
    id_equipo = int(campos[1])
    if id_equipo not in inventario:
        return "ERROR,E02"
    del inventario[id_equipo]
    return "OK,BORRADO"

# Programa principal del SERVIDOR

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
with servidor:
    servidor.bind((HOST, PUERTO))
    servidor.listen(5)
    print("Servidor de inventario en puerto", PUERTO)

    while True:
        conexion, direccion = servidor.accept()
        with conexion:
            print("Cliente conectado:", direccion)
            activo = True
            pendientes = b""

            while activo:
                datos_recibidos = conexion.recv(1024)
                if datos_recibidos == b"":
                    activo = False
                else:
                    pendientes = pendientes + datos_recibidos

                    while b"\n" in pendientes and activo:
                        mensaje, pendientes = pendientes.split(b"\n", 1)
                        solicitud = mensaje.decode("utf-8").strip()
                        campos = solicitud.split(",")
                        comando = campos[0]

                        if comando == "AGREGAR":
                            respuesta, siguiente_id = agregar(campos, siguiente_id)
                        elif comando == "CONSULTAR":
                            respuesta = consultar(campos)
                        elif comando == "BORRAR":
                            respuesta = borrar(campos)
                        elif comando == "FIN":
                            if len(campos) == 1:
                                respuesta = "OK,FIN"
                                activo = False
                            else:
                                respuesta = "ERROR,E01"
                        else:
                            respuesta = "ERROR,E01"

                        mensaje_respuesta = respuesta + "\n"
                        datos_respuesta = mensaje_respuesta.encode("utf-8")
                        conexion.sendall(datos_respuesta)

            print("Cliente desconectado:", direccion)

