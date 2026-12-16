# API REST de consulta con Flask (puerto 5000)
# La usan la ventana (tabla.py) y cualquier navegador o programa de la red.
import logging
import time

from flask import Flask, jsonify

import datos

app = Flask(__name__)
logging.getLogger("werkzeug").setLevel(logging.ERROR)   # no imprimir cada petición


def preparar(maquina):
    # Copia de la máquina con los segundos de espera que le quedan
    copia = dict(maquina)
    del copia["ultimo_segundos"]          # dato interno del monitor
    copia["espera"] = 0
    if maquina["ip"] in datos.penalizaciones:
        restante = int(datos.penalizaciones[maquina["ip"]]["hasta"] - time.time())
        if restante > 0:
            copia["espera"] = restante
    return copia


@app.get("/api/maquinas")
def listar_maquinas():
    resultado = {}
    with datos.candado:
        for nombre in datos.maquinas:
            resultado[nombre] = preparar(datos.maquinas[nombre])
    return jsonify(resultado)


@app.get("/api/maquinas/<nombre>")
def consultar_maquina(nombre):
    with datos.candado:
        if nombre in datos.maquinas:
            return jsonify(preparar(datos.maquinas[nombre]))
    return jsonify({"error": "Máquina no encontrada"}), 404


@app.get("/api/eventos")
def listar_eventos():
    return jsonify(datos.eventos[-50:])


def iniciar():
    app.run(host="0.0.0.0", port=datos.PUERTO_API)
