import socket

HOST = "192.168.10.185"
PUERTO = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
    cliente.connect((HOST, PUERTO))
    cliente.sendall(b"Josmi paga la hipoteca")
    datos = cliente.recv(1024)
    print("Respuesta del servidor:", datos.decode("utf-8"))
