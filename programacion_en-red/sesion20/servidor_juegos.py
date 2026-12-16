from flask import Flask, jsonify
import json


app = Flask(__name__)

@app.get("/juego")  # endpoint
def juego():

    return jsonify(games_json)

def main():
    global games_json
    with open ("games.json", "r", encoding="utf-8") as archivo:
        games = json.load(archivo)
        games_json = json.dumps(games)
    app.run(host="0.0.0.0", port=5000, debug=True)

if __name__ == "__main__":
    main()


