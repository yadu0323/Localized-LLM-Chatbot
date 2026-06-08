from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

OLLAMA_URL = "http://localhost:11434/api/generate"

@app.route("/")
def home():
    return """
    <h2>Local Chatbot</h2>
    <form action="/chat" method="post">
        <input type="text" name="message" placeholder="Enter message">
        <button type="submit">Send</button>
    </form>
    """

@app.route("/chat", methods=["POST"])
def chat():
    message = request.form.get("message")

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3",
            "prompt": message,
            "stream": False
        }
    )

    result = response.json()

    return f"""
    <h3>User:</h3>
    <p>{message}</p>

    <h3>Bot:</h3>
    <p>{result['response']}</p>

    <a href="/">Ask Another Question</a>
    """

if __name__ == "__main__":
    app.run(debug=True)