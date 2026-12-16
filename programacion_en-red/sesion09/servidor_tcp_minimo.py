import socket

HOST = "0.0.0.0"
PUERTO = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((HOST, PUERTO))
    servidor.listen(1)
    print(f"Servidor escuchando en {HOST}:{PUERTO}")

    conexion, direccion = servidor.accept()
    with conexion:
        print("Conexión recibida desde:", direccion)
        datos = conexion.recv(1024)
        print("Mensaje recibido:", datos.decode("utf-8"))
        conexion.sendall(b"OK desde el servidor")

        
