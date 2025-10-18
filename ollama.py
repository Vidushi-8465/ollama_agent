from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL = "phi3:mini"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()

    if not data or "prompt" not in data:
        return jsonify({"error": "Missing 'prompt' field"}), 400

    ollama_response = requests.post(OLLAMA_API_URL, json={
        "model": MODEL,
        "prompt": data["prompt"]
    })

    if ollama_response.status_code != 200:
        return jsonify({"error": "Ollama backend failed"}), 500

    result = ollama_response.json()
    return jsonify({"response": result.get("response", "").strip()})

if __name__ == "__main__":
    app.run(port=5000)
