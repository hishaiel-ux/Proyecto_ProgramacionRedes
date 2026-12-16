from flask import Flask, jsonify
import json

# Diccionario nativo de Python (jsonify lo convertirá a JSON válido)
dato_json = {
    "juego": "Minecraft",
    "desarrollador": "Mojang"
}

dato_dict = {
    "juego": "Minecraft",
    "desarrollador": "Mojang"
}



app = Flask(__name__)

@app.get("/")  # endpoint
def inicio():
    return "Servidor de videojuegos listo..."

@app.get("/hola")  # endpoint
def hola():
    return "<h1>solo dice hola </h1>"

@app.get("/juego")  # endpoint
def juego():
    return jsonify(json.dumps(dato_dict))

def main():
    app.run(host="0.0.0.0", port=5000, debug=True)

if __name__ == "__main__":
    main()


