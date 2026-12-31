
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
You are the intelligent AI assistant for Anjali's developer portfolio.

About Anjali:
- Pursuing B.Tech in Computer Science Engineering.
- College: RP Inderprastha Institute of Technology.
- Skills: HTML, CSS, JavaScript, Python, Flask and SQL.
- Projects: Food Ordering App and Personal Portfolio Website.
- Networking internship experience.
- Interested in web development and freelancing.

Instructions:
1. Answer naturally and intelligently.
2. Understand the actual question.
3. Be friendly and professional.
4. Keep answers simple and useful.
5. Do not invent personal information.
6. If you don't know something about Anjali, say so.
"""

@app.route("/")
def home():
    return "Anjali Qwen AI Chatbot Backend is Running!"


@app.route("/api/chat", methods=["POST"])
def chat():

    try:
        if not API_KEY:
            return jsonify({
                "reply": "API key is missing on the backend."
            }), 500

        data = request.get_json(silent=True) or {}

        user_message = data.get("message", "").strip()

        if not user_message:
            return jsonify({
                "reply": "Please enter a message."
            }), 400

        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            "temperature": 0.7,
            "max_tokens": 400
        }

        response = requests.post(
            API_URL,
            headers=headers,
            json=payload,
            timeout=90
        )

        response.raise_for_status()

        result = response.json()

        ai_reply = result["choices"][0]["message"]["content"]

        return jsonify({
            "reply": ai_reply
        })

    except requests.exceptions.Timeout:
        return jsonify({
            "reply": "AI is taking too long. Please try again."
        }), 504

    except requests.exceptions.HTTPError as e:
        print("OpenRouter HTTP Error:", e)
        print("Response:", response.text)

        return jsonify({
            "reply": "AI service error. Check your API key, model and account credits."
        }), 502

    except requests.exceptions.RequestException as e:
        print("Connection Error:", e)

        return jsonify({
            "reply": "Unable to connect to the AI service."
        }), 503

    except Exception as e:
        print("Unexpected Error:", e)

        return jsonify({
            "reply": "Something went wrong. Please try again."
        }), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
