from flask import Flask

app = Flask(__name__)

@app.get("/") #endpoint<
def inicio():
    return "Servidor de videojuegos listo... "

def main():
    app.run(host="0.0.0.0", port=5000)

if __name__ == "__main__":
    main()
