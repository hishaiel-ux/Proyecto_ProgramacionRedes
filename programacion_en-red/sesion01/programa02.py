#Programa que conecta a un servicio
#
#Autor: Horus
#Fecha 19/06/2024
#Version 1.0

ip = input ("IP:")
puerto = int(input("Puerto:"))

##
#Puerto 22: SSH
#Puerto 80: HTTP
#Puerto 3306 MYSQL
#Otro puerto: Desconocido

destino = ""
if puerto == 22 :
    destino = "SSH"
elif puerto == 80 :
    destino = "HTTP"
elif puerto == 3306 :
    destino = "MYSQL"
else:
    destino = "Desconocido"

print(f"conectando a {ip} por el protocolo {destino}")


