inicio = int(input("Ingrese el numero de inicio: "))
fin = int(input("Ingrese el numero de fin: "))

for tabla in range(inicio, fin + 1):
    print(f"Tabla del {tabla}:")
    for x in range(1, 11):
        t = tabla * x
        print(f"{tabla} x {x} = {t}")
    print("--------------------")