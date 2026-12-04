import os
from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
from dotenv import load_dotenv
import requests
import json

# Load environment variables
load_dotenv("config.env")

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "social-media-agent-secret-2024")
CORS(app)

# WatsonX configuration
WATSONX_API_KEY = os.getenv("WATSONX_API_KEY", "z2E9MIvqJ5HnIbPWeHtzACD-Nn-EguKtQ9ySv5gwypdb")
WATSONX_PROJECT_ID = os.getenv("WATSONX_PROJECT_ID", "428f206b-7e0f-424c-b1f8-59dd7db3bbc5")
WATSONX_URL = os.getenv("WATSONX_URL", "https://us-south.ml.cloud.ibm.com")


def get_iam_token():
    """Retrieve IBM Cloud IAM access token."""
    iam_url = "https://iam.cloud.ibm.com/identity/token"
    headers = {"Content-Type": "application/x-www-form-urlencoded"}
    data = {
        "grant_type": "urn:ibm:params:oauth:grant-type:apikey",
        "apikey": WATSONX_API_KEY,
    }
    response = requests.post(iam_url, headers=headers, data=data, timeout=30)
    response.raise_for_status()
    return response.json()["access_token"]


def call_watsonx(prompt: str, max_tokens: int = 800) -> str:
    """Call the WatsonX text generation API."""
    try:
        token = get_iam_token()
        url = f"{WATSONX_URL}/ml/v1/text/generation?version=2023-05-29"
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
        payload = {
            "model_id": "ibm/granite-13b-chat-v2",
            "input": prompt,
            "parameters": {
                "decoding_method": "greedy",
                "max_new_tokens": max_tokens,
                "min_new_tokens": 30,
                "stop_sequences": [],
                "repetition_penalty": 1.1,
            },
            "project_id": WATSONX_PROJECT_ID,
        }
        response = requests.post(url, headers=headers, json=payload, timeout=60)
        response.raise_for_status()
        result = response.json()
        return result["results"][0]["generated_text"].strip()
    except requests.exceptions.RequestException as e:
        return f"Error communicating with WatsonX: {str(e)}"
    except (KeyError, IndexError) as e:
        return f"Unexpected response format from WatsonX: {str(e)}"


# ─────────────────────────────────────────────
# Routes
# ─────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json()
    platform = data.get("platform", "Twitter")
    tone = data.get("tone", "Professional")
    topic = data.get("topic", "")
    post_type = data.get("post_type", "Post")
    keywords = data.get("keywords", "")
    audience = data.get("audience", "General")
    include_hashtags = data.get("include_hashtags", True)
    include_emoji = data.get("include_emoji", True)

    if not topic.strip():
        return jsonify({"error": "Topic cannot be empty."}), 400

    hashtag_instruction = "Include relevant hashtags." if include_hashtags else "Do not include hashtags."
    emoji_instruction = "Use emojis where appropriate." if include_emoji else "Do not use emojis."
    keyword_line = f"Keywords to include: {keywords}." if keywords else ""
    char_limits = {
        "Twitter": "Keep it under 280 characters.",
        "Instagram": "Up to 2200 characters, visually descriptive.",
        "LinkedIn": "Professional, up to 3000 characters.",
        "Facebook": "Engaging, up to 500 characters.",
        "TikTok": "Short, punchy, trend-aware, under 150 characters.",
    }
    char_note = char_limits.get(platform, "")

    prompt = (
        f"You are a professional social media content creator. "
        f"Write a {tone.lower()} {post_type.lower()} for {platform} targeting a {audience} audience "
        f"about the following topic: {topic}. "
        f"{keyword_line} {char_note} {hashtag_instruction} {emoji_instruction} "
        f"Output only the post content, nothing else."
    )

    generated = call_watsonx(prompt, max_tokens=600)
    return jsonify({"result": generated})


@app.route("/improve", methods=["POST"])
def improve():
    data = request.get_json()
    original = data.get("original", "")
    instruction = data.get("instruction", "Make it more engaging")

    if not original.strip():
        return jsonify({"error": "Original post cannot be empty."}), 400

    prompt = (
        f"You are a social media expert. Rewrite the following post based on this instruction: "
        f'"{instruction}". Keep the same platform intent and voice. '
        f"Output only the improved post content.\n\nOriginal post:\n{original}"
    )

    improved = call_watsonx(prompt, max_tokens=600)
    return jsonify({"result": improved})


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    post_text = data.get("post", "")

    if not post_text.strip():
        return jsonify({"error": "Post text cannot be empty."}), 400

    prompt = (
        f"Analyze the following social media post and provide:\n"
        f"1. Estimated engagement score (1-10)\n"
        f"2. Tone (e.g., Friendly, Professional, Humorous)\n"
        f"3. Target audience\n"
        f"4. Strengths (2-3 bullet points)\n"
        f"5. Suggestions for improvement (2-3 bullet points)\n\n"
        f"Post:\n{post_text}\n\n"
        f"Format the response clearly with the labels above."
    )

    analysis = call_watsonx(prompt, max_tokens=700)
    return jsonify({"result": analysis})


@app.route("/hashtags", methods=["POST"])
def hashtags():
    data = request.get_json()
    topic = data.get("topic", "")
    platform = data.get("platform", "Instagram")

    if not topic.strip():
        return jsonify({"error": "Topic cannot be empty."}), 400

    prompt = (
        f"Generate 15 highly relevant and trending hashtags for a {platform} post about: {topic}. "
        f"Output only the hashtags, one per line, starting with #."
    )

    result = call_watsonx(prompt, max_tokens=300)
    return jsonify({"result": result})


@app.route("/caption", methods=["POST"])
def caption():
    data = request.get_json()
    description = data.get("description", "")
    platform = data.get("platform", "Instagram")
    tone = data.get("tone", "Casual")

    if not description.strip():
        return jsonify({"error": "Image description cannot be empty."}), 400

    prompt = (
        f"Write a {tone.lower()} {platform} caption for an image described as: {description}. "
        f"Include relevant hashtags and emojis. Output only the caption."
    )

    result = call_watsonx(prompt, max_tokens=400)
    return jsonify({"result": result})


@app.route("/health")
def health():
    return jsonify({"status": "ok", "service": "Social Media Agent"})


if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG", "False") == "True", host="0.0.0.0", port=5000)
