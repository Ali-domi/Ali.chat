from flask import Flask, request, jsonify
import requests, os

app = Flask(__name__)


API_KEY = os.getenv("OPENAI_API_KEY")


GPT_URL = "https://api.openai.com/v1/chat/completions"

@app.route("/chat")
def chat():
    txt = request.args.get("text", "")
    r = requests.post(
        GPT_URL,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "gpt-4o-mini", 
            "messages": [{"role": "user", "content": txt}]
        }
    )
    data = r.json()
    return jsonify({"reply": data["choices"][0]["message"]["content"]})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)