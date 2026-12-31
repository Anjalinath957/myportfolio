
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "Anjali Portfolio Chatbot is Running!"

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "").lower().strip()

    if not message:
        return jsonify({"reply": "Please enter a message."}), 400

    if any(word in message for word in ["hello", "hi", "hey"]):
        reply = "Hello! Welcome to Anjali's portfolio. How can I help you?"

    elif "project" in message:
        reply = "Anjali has worked on a Food Ordering App and a Personal Portfolio Website."

    elif any(word in message for word in ["skill", "technology"]):
        reply = "Anjali's skills include HTML, CSS, JavaScript, Python, Flask and SQL."

    elif any(word in message for word in ["education", "college", "degree", "study"]):
        reply = "Anjali is pursuing B.Tech in Computer Science Engineering at RP Inderprastha Institute of Technology. Expected graduation: 2027."

    elif any(word in message for word in ["hire", "job", "freelance", "work"]):
        reply = "Thank you for your interest! Anjali would love to discuss professional opportunities. Please use the Contact section of her portfolio."

    elif any(word in message for word in ["website", "business", "restaurant", "portfolio"]):
        reply = "Anjali can discuss website development using HTML, CSS, JavaScript, Python and Flask. What type of website do you need?"

    elif "contact" in message:
        reply = "Please visit the Contact section of Anjali's portfolio to get in touch."

    elif "experience" in message:
        reply = "Anjali has networking internship experience and practical project development experience."

    else:
        reply = "I can help you learn about Anjali's skills, education, projects and website development services. What would you like to know?"

    return jsonify({"reply": reply})

if __name__ == "__main__":
    import os
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
