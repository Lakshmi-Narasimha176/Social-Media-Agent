# 🤖 Social Media Agent

An AI-powered social media content creation tool built with **Streamlit**, **Flask**, and **IBM watsonx.ai** using the Granite model.

🌐 **Live Streamlit app:** [Open the app](https://social-media-agentgit-zrbb8suwa746p6gncaydbh.streamlit.app/)

## 📄 Project Documents

1. [Problem Statement](problem_statement_10_social_media_agent.pdf)
2. [Social Media Agent Presentation](Social%20Media%20Agent.pptx)

## ✨ Features

| Tool | Description |
|---|---|
| ✍️ **Generate Post** | Create platform-specific posts with tone, audience, and emoji controls |
| 🔄 **Improve Post** | Rewrite existing posts with AI refinement instructions |
| 📊 **Analyze Post** | Get an engagement estimate, tone analysis, and improvement tips |
| **# Hashtags** | Generate 15 relevant hashtags for a topic |
| 🖼️ **Image Caption** | Write captions from an image description |

**Supported platforms:** Twitter, Instagram, LinkedIn, Facebook, and TikTok.

## 🧩 Applications

- **Streamlit** (`streamlit_app.py`) is the standalone app. It calls watsonx.ai directly; Flask does not need to be running.
- **Flask** (`app.py`) provides a separate web UI and JSON API.

Both apps use the `ibm/granite-13b-chat-v2` model. Set `WATSONX_API_KEY` and `WATSONX_PROJECT_ID` in the environment where the app runs. `WATSONX_URL` is optional and defaults to `https://us-south.ml.cloud.ibm.com`. Keep credentials private; do not add them to source control.

## 🚀 Run Locally

The commands below assume a terminal opened at the repository root.

### Streamlit app

```bash
cd social_media_agent
pip install -r requirements.txt
streamlit run streamlit_app.py
```

Open **http://localhost:8501**.

### Optional Flask web UI/API

In another terminal:

```bash
cd social_media_agent
pip install -r requirements.txt
python app.py
```

Open **http://localhost:5000**. The API also exposes `POST /generate`, `/improve`, `/analyze`, `/hashtags`, and `/caption`, plus `GET /health`.

## 🗂️ Project Structure

```text
.
├── problem_statement_10_social_media_agent.pdf
├── Social Media Agent.pptx
├── requirements.txt                 # Streamlit deployment dependencies
└── social_media_agent/
    ├── app.py                       # Flask web UI and JSON API
    ├── streamlit_app.py             # Standalone Streamlit app
    ├── config.env                   # Local environment configuration
    ├── requirements.txt             # Dependencies for local app development
    ├── templates/                   # Flask HTML templates
    └── static/css/style.css         # Flask UI styles
```

## 🛠️ Tech Stack

- **AI:** IBM watsonx.ai — `ibm/granite-13b-chat-v2`
- **Apps:** Streamlit and Flask
- **Styling:** Custom responsive CSS for the Flask UI; Streamlit styling for the standalone app
- **Configuration:** Environment variables, loaded locally with `python-dotenv`
