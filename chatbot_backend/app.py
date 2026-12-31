
from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:0.5b"

@app.route("/")
def home():
    return "AI Portfolio Chatbot is Running!"

@app.route("/api/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True) or {}
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"reply": "Please enter a message."}), 400

    prompt = f"""
You are Anjali's professional portfolio assistant.

About Anjali:
- She is pursuing B.Tech in Computer Science Engineering.
- College: RP Inderprastha Institute of Technology.
- Expected graduation: 2027.
- Skills: HTML, CSS, JavaScript, Python, Flask and SQL.
- Projects: Food Ordering App and Personal Portfolio Website.
- She has networking internship experience.

Your responsibilities:
- Answer questions about Anjali's skills, education and projects.
- Help visitors interested in hiring or collaborating.
- Help clients discuss website development requirements.
- Ask what type of website they need.
- Be friendly, professional and simple.
- Never invent prices, contact details or experience.
- If you don't know something, say so honestly.

Visitor's message:
{user_message}

Your response:
"""

    try:
        response = requests.post(
    OLLAMA_URL,
    json={
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "keep_alive": "10m",
        "options": {
            "num_predict": 100,
            "temperature": 0.3,
            "num_ctx": 1024
        }
    },
    timeout=60
)

        response.raise_for_status()

        result = response.json()
        reply = result.get("response", "").strip()

        return jsonify({
            "reply": reply or "Sorry, please try again."
        })

    except requests.exceptions.ConnectionError:
        return jsonify({
            "reply": "Ollama is not running. Please start Ollama."
        }), 503

    except requests.exceptions.Timeout:
        return jsonify({
            "reply": "AI is taking too long. Please try again."
        }), 504

    except requests.exceptions.RequestException as error:
        print("Ollama error:", error)
        return jsonify({
            "reply": "Something went wrong with the AI server."
        }), 500


if __name__ == "__main__":
    import os
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
