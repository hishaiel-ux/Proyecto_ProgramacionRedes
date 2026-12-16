texto = "Esto va a ser cifrado"
K = 2
print(f"Texto original: {texto}")
print(f"Texto cifrado: ", end="")
for c in texto:
    c_valor = ord(c)
    c_cifrado = chr(c_valor + K)
    print(f"{c_cifrado}", end="")