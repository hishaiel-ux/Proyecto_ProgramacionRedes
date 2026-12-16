with open("numero_texto.txt", "w", encoding="utf-8") as f:
    f.write("1000")

with open("datosbig.bin", "wb") as f:
    f.write((1000).to_bytes(4, byteorder="big"))

with open("datoslittle.bin", "wb") as f:
    f.write((1000).to_bytes(4, byteorder="little"))

