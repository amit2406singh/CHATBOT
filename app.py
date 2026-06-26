from flask import Flask, request, jsonify
from flask_cors import CORS
from groq import Groq
from config import GROQ_API_KEY

app = Flask(__name__)
CORS(app)

client = Groq(api_key=GROQ_API_KEY)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",   
            messages=[{"role": "user", "content": user_message}]
        )
        reply = response.choices[0].message.content
        return jsonify({"reply": reply})
    except Exception as e:
        print("Error in /chat:", e)
        return jsonify({"error": str(e)})
if __name__ == "__main__":
 app.run(debug=True)
 