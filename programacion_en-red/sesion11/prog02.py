import socket  

HOST = "127.0.0.1"  
PUERTO = 5000  

print("OPERACIONES: suma, resta, multiplicacion, division")  
print("Ejemplo de uso: suma 10 20")
print("Escribe 'salir' para terminar")  #[cite: 5]

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:  
    cliente.connect((HOST, PUERTO))  

    while True:
        operacion = input("operación> ")  
        cliente.sendall(operacion.encode("utf-8"))  

        datos = cliente.recv(1024)  #[cite: 1]
        respuesta = datos.decode("utf-8")  
        print("Respuesta del servidor:", respuesta)

        if operacion.split(" ")[0] == "salir":  
            break