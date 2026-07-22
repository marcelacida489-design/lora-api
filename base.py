from flask import Flask, request, jsonify, send_from_directory
app = Flask(__name__)

dados = {
    "contador": 0,
    "rssi": 0
}

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/dados", methods=["POST"])
def receber():

    global dados

    dados = request.json

    print("Recebido:")
    print(dados)

    return jsonify({"status":"OK"})


@app.route("/dados", methods=["GET"])
def consultar():

    return jsonify(dados)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)