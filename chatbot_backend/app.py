
import os
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

API_KEY = os.getenv("OPENROUTER_API_KEY")
API_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "qwen/qwen3.6-flash"

SYSTEM_PROMPT = """
You are Anjali's intelligent AI assistant.

Anjali is a B.Tech Computer Science Engineering student
at RP Inderprastha Institute of Technology.
Expected graduation: 2027.

Skills: HTML, CSS, JavaScript, Python, Flask and SQL.
Projects: Food Ordering App and Personal Portfolio Website.
She has networking internship experience.

Answer general questions intelligently.
Explain technical concepts with examples.
Help visitors with website development enquiries.
Answer naturally, clearly and professionally.
Never invent Anjali's personal details.
Do not use predefined answers.
"""

@app.route("/")
def home():
    return "Anjali Qwen AI Chatbot Backend is Running!"

@app.route("/api/chat", methods=["POST"])
def chat():
    try:
        if not API_KEY:
            return jsonify({"reply": "OpenRouter API key is missing."}), 500

        data = request.get_json(silent=True) or {}
        user_message = data.get("message", "").strip()

        if not user_message:
            return jsonify({"reply": "Please enter a message."}), 400

        response = requests.post(
            API_URL,
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": MODEL,
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_message}
                ],
                "temperature": 0.7,
                "max_tokens": 1500
            },
            timeout=90
        )

        response.raise_for_status()
        result = response.json()

        ai_reply = result["choices"][0]["message"]["content"]

        return jsonify({"reply": ai_reply})

    except requests.exceptions.RequestException as error:
        print("OpenRouter error:", error)
        return jsonify({"reply": "AI service connection failed. Check backend logs."}), 502

    except Exception as error:
        print("Unexpected error:", error)
        return jsonify({"reply": "Something went wrong. Check backend logs."}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
