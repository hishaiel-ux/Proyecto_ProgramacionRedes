texto= "Mi texto"
textoCodificado = texto.encode("UTF-8")
print(texto, textoCodificado)
print(b"Otro Texto")
textoDecodificado=textoCodificado.decode()
print(f"Texto decodificado = {textoDecodificado} ")
