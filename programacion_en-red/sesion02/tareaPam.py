def obtener_red(ip):

    cont = 0

    red = ""

    for x in ip:

        if x == ".":

            cont = cont + 1

        if cont < 3:

            red = red + x

    return red



def obtener_host(ip):

    cont = 0

    host = ""

    for x in ip:

        if x == ".":

            cont = cont + 1

        if cont == 3:

            host = host + x

    return host



def determinar_clase(ip):

    cont = 0

    red = ""

    num1 = ""

    aux = 0

    for x in ip:

        if x == ".":

            cont = cont + 1

        if cont < 1:

            red = red + x

        if cont == 1:

            num1 = int(red)

            if 192 <= num1 <= 223:

                return "C"

    aux = aux + 1



def obtener_rango(ip):

    red = obtener_red(ip)

    rango = red + ".1 - " + red + ".254"

    return rango

def obtener_broadcast(ip):

    red = obtener_red(ip)

    broadcast = red + ".255"

    return broadcast

ip = "192.168.100.5"

print(ip)

print(f"Clase: {determinar_clase(ip)}")

print(f"Red: {obtener_red(ip)}.0/24")

print(f"Host: {obtener_host(ip)}")

print(f"Rango: {obtener_rango(ip)}")

print(f"Broadcast: {obtener_broadcast(ip)}")    