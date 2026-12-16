import prog02
entrada=""
while True:
    if entrada=="exit": 
        break
    entrada=input("Escribe los numeros: ")
    with open("ventas.txt", "w") as ventas:
        ventas.write(entrada)
        prog02.sumador(r)

print("fin de proceso")

