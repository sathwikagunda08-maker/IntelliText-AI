
import os

from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Connect to Groq
api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key) if api_key else None


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/process", methods=["POST"])
def process():
    data = request.get_json(silent=True) or {}

    user_text = data.get("text", "").strip()
    action = data.get("action", "")

    if not user_text:
        return jsonify({"response": "Please enter some text."}), 400

    if client is None:
        return jsonify({
            "response": "Groq API key is missing. Check your .env file."
        }), 500

    prompts = {
        "chat": "Answer the following question clearly and helpfully: ",
        "summarize": "Summarize the following text in simple language: ",
        "grammar": "Correct the grammar. Return only the corrected text: ",
        "rewrite": "Rewrite the following text professionally while preserving its meaning: "
    }

    if action not in prompts:
        return jsonify({"response": "Invalid action."}), 400

    prompt = prompts[action] + user_text

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        result = response.choices[0].message.content

        return jsonify({"response": result})

    except Exception as error:
        print("GROQ ERROR:", repr(error), flush=True)
        app.logger.exception("Groq API request failed")

        return jsonify({
            "response": "AI request failed: " + str(error)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
