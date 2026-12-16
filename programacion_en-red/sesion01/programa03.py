#Programa calculo de latencia
#PIde una direccion ip origen, una destno
#Pide por unput 5 valores de latencia (pings)
#Saca el promedio (p1+p2+p3+p4+p5)/5
#Si el promedio > 100 alta latencia, sino esta la latencia ok
#Autor: Horus
#Fecha 19/06/2024
#Version 1.0

ipOrigen = input ("IP1:")
ipDestino = input ("IP2:")

contador = 0
suma = 0
while contador < 5:
    contador += 1
    p = int(input ("latencia:"))
    suma += p
contador += 1

latencia = suma/5

print (f"La latencia promedio es de {latencia} ms")

if latencia > 100:
    print(f"La latencia de {ipOrigen} hacia {ipDestino} es OK")
elif latencia < 100:
    print (f"La latencia de {ipOrigen} hacia {ipDestino} es alta")
print({latencia})