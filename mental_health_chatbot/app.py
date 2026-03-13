from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

responses = {
    "stress": "Try deep breathing and take short breaks. You are doing well 💙",
    "sad": "It's okay to feel sad sometimes. You are not alone 🤗",
    "depressed": "You matter a lot. Please talk to someone you trust ❤️",
    "study": "Make a timetable and study in 25-minute sessions 📚",
    "motivation": "Believe in yourself. Great things are coming 🌟",
    "anxiety": "Close your eyes and breathe slowly for 1 minute 🧘",
    "help": "Mental Health Helpline: +91 9259609279 , +91 79834 39117(India) 📞"
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    msg = data["message"].lower()

    for key in responses:
        if key in msg:
            return jsonify({"reply": responses[key]})

    return jsonify({"reply": "I am listening. Please tell me more 💬"})

if __name__ == "__main__":
    app.run(debug=True)
