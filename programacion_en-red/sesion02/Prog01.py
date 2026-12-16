for x in range(3,7,2):
    print(x)

tabla = int(input("Ingrese el numero de la tabla que desea ver: "))
inicio = int(input("Ingrese el numero de inicio: "))
fin = int(input("Ingrese el numero de fin: "))
for i in range(inicio, fin + 1):
    t = tabla * i
    print(f"{tabla} x {i} = {t}")