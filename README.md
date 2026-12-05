# 🤖 Social Media Agent

An AI-powered social media content creation tool built with **Streamlit** and **IBM WatsonX** (Granite model).

🌐 **Live App:** [https://social-media-agentgit-zrbb8suwa746p6gncaydbh.streamlit.app/](https://social-media-agentgit-zrbb8suwa746p6gncaydbh.streamlit.app/)

## 📄 Project Documents

1. [Problem Statement](problem_statement_10_social_media_agent.pdf)
2. [Social Media Agent Presentation](Social%20Media%20Agent.pptx)

---

## ✨ Features

| Tool | Description |
|---|---|
| ✍️ **Generate Post** | Create platform-specific posts with tone, audience, and emoji controls |
| 🔄 **Improve Post** | Rewrite existing posts with AI refinement instructions |
| 📊 **Analyze Post** | Get engagement score, tone analysis, and improvement tips |
| **# Hashtags** | Generate 15 trending, relevant hashtags for any topic |
| 🖼️ **Image Caption** | Write captions from an image description |

**Supported Platforms:** Twitter, Instagram, LinkedIn, Facebook, TikTok

---

## 🗂️ Project Structure

```
Social-Media-Agent/
├── social_media_agent/
│   ├── streamlit_app.py    # Standalone Streamlit app (WatsonX embedded)
│   ├── app.py              # Flask API backend (optional local use)
│   ├── config.env          # Environment variables (API keys)
│   ├── requirements.txt    # Python dependencies
│   ├── templates/
│   │   ├── base.html       # Shared HTML layout
│   │   └── index.html      # Flask web UI page
│   └── static/css/
│       └── style.css       # Dark-theme stylesheet
└── requirements.txt        # Root requirements (used by Streamlit Cloud)
```

---

## 🚀 Run Locally

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure environment

Edit `social_media_agent/config.env` with your WatsonX credentials:

```
WATSONX_API_KEY=your_api_key
WATSONX_PROJECT_ID=your_project_id
WATSONX_URL=https://us-south.ml.cloud.ibm.com
```

### 3. Run the Streamlit app

```bash
streamlit run social_media_agent/streamlit_app.py
```

Open: **http://localhost:8501**

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| AI Backend | IBM WatsonX — `ibm/granite-13b-chat-v2` |
| Web App | Streamlit |
| Styling | Custom CSS (dark theme, mobile-responsive) |
| Config | python-dotenv |
| Hosting | Streamlit Community Cloud (free) |

---

## ⚙️ WatsonX Configuration

| Setting | Value |
|---|---|
| Model | `ibm/granite-13b-chat-v2` |
| URL | `https://us-south.ml.cloud.ibm.com` |
| Auth | IBM Cloud IAM token (auto-refreshed) |
| Region | `us-south` |
