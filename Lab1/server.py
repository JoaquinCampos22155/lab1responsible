from flask import Flask, request, jsonify
from rules import moderate_text

app = Flask(__name__)


@app.route("/moderate", methods=["POST"])
def moderate():

    try:

        data = request.get_json()

        if data is None or "text" not in data:
            return jsonify({
                "error": "text is required"
            }), 400

        text = data["text"]

        result = moderate_text(text)

        return jsonify(result), 200

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":

    print("Servidor escuchando en 0.0.0.0:8000")

    app.run(
        host="0.0.0.0",
        port=8000
    )