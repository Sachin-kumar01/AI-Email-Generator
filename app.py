from flask import Flask, render_template, request, jsonify
from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get API Key
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise Exception("❌ GEMINI_API_KEY not found in .env file")

# Initialize Gemini Client
client = genai.Client(api_key=API_KEY)

# Flask App
app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    try:
        data = request.get_json()

        recipient = data.get("recipient")
        email_type = data.get("type")
        tone = data.get("tone")
        purpose = data.get("purpose")

        prompt = f"""
Write a professional email.

Recipient: {recipient}

Email Type: {email_type}

Tone: {tone}

Purpose:
{purpose}

Instructions:
- Write a complete professional email.
- Include a suitable subject line.
- Return only the email.
"""

        response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
        )

        return jsonify({
            "success": True,
            "email": response.text
        })

    except Exception as e:
        print("\n========== GEMINI ERROR ==========")
        print(type(e).__name__)
        print(e)
        print("==================================\n")

        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)