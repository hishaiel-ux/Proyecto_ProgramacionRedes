#Separar segmento de red y de host de una direccion IP /24
ip = input("Ingrese la direccion IP: ")

def imprime_red(ip):
    contador = 0
    print(f"La direccion de red es: ", end="")
    for i in ip:
        if contador == 3:
            print(f"0/24")
            break
        else:
            if i != ".":
                print(i, end="")
            else:
                if contador < 3:
                    print(i, end="")
                    contador = contador +1

def imprime_host(ip):
    contador = 0
    print(f"La direccion de host es: .", end="")
    for x in ip:
        if contador==3:
            print(f"{x}", end="")
        else:
            if x != ".":
                continue
            else:
                if contador < 3:
                    contador = contador +1
    print()

def imprime_broadcast(ip):
    contador = 0
    print(f"La direccion de broadcast es: ", end="")
    for i in ip:
        if contador == 3:
            print(f"255")
            break
        else:
            if i != ".":
                print(i, end="")
            else:
                if contador < 3:
                    print(i, end="")
                    contador = contador +1

def imprime_clase(ip):
    primerOcteto = ""
    for i in ip:
        if i != ".":
            primerOcteto = primerOcteto + i
        else:
            break
    primerOcteto = int(primerOcteto)
    if primerOcteto >= 1 and primerOcteto <= 128:
        print(f"La direccion IP {ip} es de clase A")
    elif primerOcteto >= 129 and primerOcteto <= 191:
        print(f"La direccion IP {ip} es de clase B")
    elif primerOcteto >= 192 and primerOcteto <= 223:
        print(f"La direccion IP {ip} es de clase C")


imprime_red(ip)
imprime_host(ip)
imprime_broadcast(ip)
imprime_clase(ip)