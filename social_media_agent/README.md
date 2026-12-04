# 🤖 Social Media Agent

An AI-powered social media content creation tool built with **Flask**, **Streamlit**, and **IBM WatsonX** (Granite model).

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
social_media_agent/
├── app.py                  # Flask API backend (WatsonX integration)
├── streamlit_app.py        # Streamlit frontend (connects to Flask)
├── config.env              # Environment variables (API keys)
├── requirements.txt        # Python dependencies
├── templates/
│   ├── base.html           # Shared HTML layout (navbar, footer, JS utils)
│   └── index.html          # Main Flask web UI page
└── static/
    └── css/
        └── style.css       # Full dark-theme stylesheet
```

---

## 🚀 Quick Start

### 1. Install dependencies

```bash
cd social_media_agent
pip install -r requirements.txt
```

### 2. Configure environment (already pre-filled)

The `config.env` file contains your WatsonX credentials:

```
WATSONX_API_KEY=z2E9MIvqJ5HnIbPWeHtzACD-Nn-EguKtQ9ySv5gwypdb
WATSONX_PROJECT_ID=428f206b-7e0f-424c-b1f8-59dd7db3bbc5
WATSONX_URL=https://us-south.ml.cloud.ibm.com
```

### 3a. Run the Flask Web UI

```bash
python app.py
```

Open: **http://localhost:5000**

### 3b. Run the Streamlit Frontend

> ⚠️ The Streamlit app requires the Flask server to be running first.

Open **two terminals**:

**Terminal 1 — start Flask:**
```bash
python app.py
```

**Terminal 2 — start Streamlit:**
```bash
streamlit run streamlit_app.py
```

Open: **http://localhost:8501**

---

## 🔌 Flask API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Main Flask web UI |
| `POST` | `/generate` | Generate a new social media post |
| `POST` | `/improve` | Improve an existing post |
| `POST` | `/analyze` | Analyze a post for quality/engagement |
| `POST` | `/hashtags` | Generate hashtags for a topic |
| `POST` | `/caption` | Generate an image caption |
| `GET` | `/health` | Health check |

### Example — Generate Post

```bash
curl -X POST http://localhost:5000/generate \
  -H "Content-Type: application/json" \
  -d '{
    "platform": "Twitter",
    "tone": "Casual",
    "topic": "Launching our new AI analytics dashboard",
    "post_type": "Post",
    "audience": "Developers",
    "include_hashtags": true,
    "include_emoji": true
  }'
```

---

## 🎨 UI / CSS Design

The CSS (`static/css/style.css`) uses a **dark theme** with:

- CSS custom properties (variables) for easy theming
- Gradient headings (Indigo → Pink → Cyan)
- Platform-coloured icon badges per social network
- Responsive 2-column tool layout (stacks to 1 column on mobile)
- Interactive elements: platform pill selectors, tabs, toast notifications, character counters, hashtag chips
- Streamlit-compatible inline CSS for the Streamlit frontend

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| AI Backend | IBM WatsonX — `ibm/granite-13b-chat-v2` |
| API Server | Flask 3 + Flask-CORS |
| Web UI | Jinja2 HTML templates + Vanilla JS |
| Streamlit App | Streamlit 1.35 |
| Styling | Custom CSS (dark theme, mobile-responsive) |
| Config | python-dotenv |

---

## ⚙️ WatsonX Configuration

| Setting | Value |
|---|---|
| Model | `ibm/granite-13b-chat-v2` |
| URL | `https://us-south.ml.cloud.ibm.com` |
| Auth | IBM Cloud IAM token (auto-refreshed) |
| Region | `us-south` |
