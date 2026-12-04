"""
Social Media Agent — Streamlit Frontend
Connects to the Flask API backend at http://localhost:5000
"""

import streamlit as st
import requests
import json

FLASK_BASE = "http://localhost:5000"

# ─────────────────────────────────────────────
# Page config
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Social Media Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# Injected CSS — matches the Flask dark theme
# ─────────────────────────────────────────────
st.markdown("""
<style>
/* ── Global ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
  font-family: 'Inter', 'Segoe UI', system-ui, sans-serif !important;
}

/* Dark background */
.stApp { background-color: #0f1117; }

/* Sidebar */
[data-testid="stSidebar"] {
  background: #1a1d27 !important;
  border-right: 1px solid #2e3350;
}
[data-testid="stSidebar"] * { color: #e2e8f0 !important; }

/* Main area text */
h1, h2, h3, h4, p, span, label { color: #e2e8f0 !important; }

/* Gradient headings */
.gradient-title {
  background: linear-gradient(90deg, #6366f1, #f472b6, #22d3ee);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  font-size: 2.2rem;
  font-weight: 800;
  line-height: 1.2;
}

/* Cards */
.sma-card {
  background: #1a1d27;
  border: 1px solid #2e3350;
  border-radius: 14px;
  padding: 1.4rem 1.5rem;
  margin-bottom: 1rem;
}

/* Result box */
.result-box {
  background: #22263a;
  border: 1px solid #2e3350;
  border-radius: 10px;
  padding: 1.1rem;
  font-size: 0.93rem;
  color: #e2e8f0 !important;
  line-height: 1.7;
  white-space: pre-wrap;
  word-break: break-word;
  min-height: 90px;
}

/* Hashtag chips */
.ht-chip {
  display: inline-block;
  background: rgba(99,102,241,0.12);
  border: 1px solid rgba(99,102,241,0.3);
  border-radius: 20px;
  padding: 0.28rem 0.75rem;
  font-size: 0.82rem;
  color: #22d3ee !important;
  margin: 0.2rem;
}

/* WatsonX badge */
.wx-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  background: rgba(99,102,241,0.12);
  border: 1px solid rgba(99,102,241,0.3);
  border-radius: 20px;
  padding: 0.3rem 0.9rem;
  font-size: 0.8rem;
  color: #6366f1 !important;
  font-weight: 600;
}

/* Stat cards */
.stat-row { display: flex; gap: 0.75rem; flex-wrap: wrap; margin: 1rem 0; }
.stat-card {
  flex: 1; min-width: 110px;
  background: #1a1d27;
  border: 1px solid #2e3350;
  border-radius: 10px;
  padding: 0.9rem 1rem;
  text-align: center;
}
.stat-value { font-size: 1.5rem; font-weight: 700; color: #e2e8f0 !important; }
.stat-label { font-size: 0.72rem; color: #64748b !important; margin-top: 0.2rem; }

/* Streamlit input overrides */
.stTextArea textarea,
.stTextInput input,
.stSelectbox select {
  background: #22263a !important;
  border: 1px solid #2e3350 !important;
  color: #e2e8f0 !important;
  border-radius: 10px !important;
}
.stTextArea textarea:focus,
.stTextInput input:focus {
  border-color: #6366f1 !important;
  box-shadow: 0 0 0 3px rgba(99,102,241,0.18) !important;
}

/* Buttons */
.stButton > button {
  background: linear-gradient(135deg, #6366f1, #4f52d6) !important;
  color: #fff !important;
  border: none !important;
  border-radius: 10px !important;
  font-weight: 600 !important;
  padding: 0.6rem 1.5rem !important;
  transition: all 0.2s ease !important;
  box-shadow: 0 4px 14px rgba(99,102,241,0.3) !important;
}
.stButton > button:hover {
  transform: translateY(-2px) !important;
  box-shadow: 0 6px 20px rgba(99,102,241,0.5) !important;
}

/* Divider */
hr { border-color: #2e3350 !important; }

/* Spinner text */
.stSpinner > div { color: #94a3b8 !important; }

/* Success / error messages */
.stSuccess { background: rgba(52,211,153,0.12) !important; border: 1px solid rgba(52,211,153,0.3) !important; }
.stError   { background: rgba(248,113,113,0.12) !important; border: 1px solid rgba(248,113,113,0.3) !important; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# Helper — call Flask API
# ─────────────────────────────────────────────
def api_call(endpoint: str, payload: dict) -> dict:
    try:
        resp = requests.post(
            f"{FLASK_BASE}{endpoint}",
            json=payload,
            timeout=90,
        )
        resp.raise_for_status()
        return resp.json()
    except requests.exceptions.ConnectionError:
        return {"error": "Cannot connect to the Flask server. Make sure `python app.py` is running on port 5000."}
    except requests.exceptions.Timeout:
        return {"error": "Request timed out. The WatsonX model is taking too long — please try again."}
    except Exception as e:
        return {"error": str(e)}


# ─────────────────────────────────────────────
# Sidebar
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="wx-badge">✦ IBM WatsonX AI</div>', unsafe_allow_html=True)
    st.markdown("## 🤖 Social Media Agent")
    st.markdown("AI-powered content creation for every platform.")
    st.divider()

    tool = st.radio(
        "🛠️ Select Tool",
        ["✍️ Generate Post", "🔄 Improve Post", "📊 Analyze Post", "# Hashtags", "🖼️ Image Caption"],
        index=0,
    )

    st.divider()
    st.markdown("""
    <div style="font-size:0.78rem;color:#64748b">
    <b style="color:#94a3b8">Model:</b> ibm/granite-13b-chat-v2<br>
    <b style="color:#94a3b8">Region:</b> us-south<br>
    <b style="color:#94a3b8">Backend:</b> Flask / Python<br>
    <b style="color:#94a3b8">Version:</b> 1.0.0
    </div>
    """, unsafe_allow_html=True)

    st.divider()
    st.markdown("""
    <div style="font-size:0.76rem;color:#64748b">
    Open <b style="color:#94a3b8">app.py</b> in Flask mode for the full web UI,
    or run this Streamlit app as a standalone AI tool.
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
# Header
# ─────────────────────────────────────────────
st.markdown('<div class="gradient-title">Social Media Agent 🤖</div>', unsafe_allow_html=True)
st.markdown(
    '<p style="color:#94a3b8;margin-top:0.4rem;">AI-powered social media content creation powered by IBM WatsonX Granite</p>',
    unsafe_allow_html=True,
)

# Stats row
st.markdown("""
<div class="stat-row">
  <div class="stat-card"><div class="stat-value">5</div><div class="stat-label">Platforms</div></div>
  <div class="stat-card"><div class="stat-value">5</div><div class="stat-label">AI Tools</div></div>
  <div class="stat-card"><div class="stat-value" style="color:#34d399">∞</div><div class="stat-label">Posts</div></div>
  <div class="stat-card"><div class="stat-value">⚡</div><div class="stat-label">Instant AI</div></div>
</div>
""", unsafe_allow_html=True)

st.divider()


# ─────────────────────────────────────────────
# ✍️ GENERATE POST
# ─────────────────────────────────────────────
if tool == "✍️ Generate Post":
    st.subheader("✍️ Generate Post")
    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        platform = st.selectbox("Platform", ["Twitter", "Instagram", "LinkedIn", "Facebook", "TikTok"])
        col_a, col_b = st.columns(2)
        with col_a:
            tone = st.selectbox("Tone", ["Professional", "Casual", "Humorous", "Inspirational", "Informative", "Promotional", "Empathetic"])
        with col_b:
            post_type = st.selectbox("Post Type", ["Post", "Thread starter", "Story", "Reel caption", "Ad copy", "Announcement"])

        col_c, col_d = st.columns(2)
        with col_c:
            audience = st.selectbox("Target Audience", ["General", "Teens (13–17)", "Young Adults (18–30)", "Professionals", "Parents", "Entrepreneurs", "Developers"])
        with col_d:
            keywords = st.text_input("Keywords (optional)", placeholder="e.g. AI, innovation")

        topic = st.text_area("Topic / Idea *", height=130, placeholder="Describe what you want to post about…")
        char_count = len(topic)
        col_e, col_f = st.columns(2)
        with col_e:
            include_hashtags = st.checkbox("Include Hashtags", value=True)
        with col_f:
            include_emoji = st.checkbox("Include Emoji", value=True)

        st.caption(f"{'🟡' if char_count > 425 else '🟢'} {char_count} / 500 characters")
        generate_btn = st.button("🚀 Generate Post", use_container_width=True)

    with col2:
        st.markdown("**✨ Generated Content**")
        result_placeholder = st.empty()
        result_placeholder.markdown('<div class="result-box" style="color:#64748b;font-style:italic;">Your generated post will appear here…</div>', unsafe_allow_html=True)

        if generate_btn:
            if not topic.strip():
                st.error("⚠️ Please enter a topic before generating.")
            else:
                with st.spinner("Generating with WatsonX…"):
                    data = api_call("/generate", {
                        "platform": platform,
                        "tone": tone,
                        "topic": topic,
                        "post_type": post_type,
                        "keywords": keywords,
                        "audience": audience,
                        "include_hashtags": include_hashtags,
                        "include_emoji": include_emoji,
                    })
                if "error" in data:
                    st.error(f"❌ {data['error']}")
                else:
                    result_placeholder.markdown(f'<div class="result-box">{data["result"]}</div>', unsafe_allow_html=True)
                    st.success("✅ Post generated successfully!")
                    st.code(data["result"], language=None)


# ─────────────────────────────────────────────
# 🔄 IMPROVE POST
# ─────────────────────────────────────────────
elif tool == "🔄 Improve Post":
    st.subheader("🔄 Improve Your Post")
    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        original = st.text_area("Original Post *", height=200, placeholder="Paste your existing post here…")
        instruction = st.selectbox("Improvement Goal", [
            "Make it more engaging",
            "Make it more professional",
            "Make it shorter and punchier",
            "Add more emotion and storytelling",
            "Optimize for more reach and shares",
            "Improve grammar and clarity",
            "Add a strong call-to-action",
        ])
        improve_btn = st.button("🔄 Improve Post", use_container_width=True)

    with col2:
        st.markdown("**✨ Improved Post**")
        imp_placeholder = st.empty()
        imp_placeholder.markdown('<div class="result-box" style="color:#64748b;font-style:italic;">Improved post will appear here…</div>', unsafe_allow_html=True)

        if improve_btn:
            if not original.strip():
                st.error("⚠️ Please paste your original post.")
            else:
                with st.spinner("Improving with WatsonX…"):
                    data = api_call("/improve", {"original": original, "instruction": instruction})
                if "error" in data:
                    st.error(f"❌ {data['error']}")
                else:
                    imp_placeholder.markdown(f'<div class="result-box">{data["result"]}</div>', unsafe_allow_html=True)
                    st.success("✅ Post improved!")
                    st.code(data["result"], language=None)


# ─────────────────────────────────────────────
# 📊 ANALYZE POST
# ─────────────────────────────────────────────
elif tool == "📊 Analyze Post":
    st.subheader("📊 Analyze Post")
    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        post_text = st.text_area("Post to Analyze *", height=250, placeholder="Paste the post you want to analyze here…")
        analyze_btn = st.button("📊 Analyze Post", use_container_width=True)

    with col2:
        st.markdown("**🔍 Analysis Report**")
        ana_placeholder = st.empty()
        ana_placeholder.markdown('<div class="result-box" style="color:#64748b;font-style:italic;">Analysis results will appear here…</div>', unsafe_allow_html=True)

        if analyze_btn:
            if not post_text.strip():
                st.error("⚠️ Please paste a post to analyze.")
            else:
                with st.spinner("Analyzing with WatsonX…"):
                    data = api_call("/analyze", {"post": post_text})
                if "error" in data:
                    st.error(f"❌ {data['error']}")
                else:
                    ana_placeholder.markdown(f'<div class="result-box">{data["result"]}</div>', unsafe_allow_html=True)
                    st.success("✅ Analysis complete!")


# ─────────────────────────────────────────────
# # HASHTAGS
# ─────────────────────────────────────────────
elif tool == "# Hashtags":
    st.subheader("# Hashtag Generator")
    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        ht_platform = st.selectbox("Platform", ["Instagram", "Twitter", "LinkedIn", "TikTok", "Facebook"])
        ht_topic = st.text_input("Topic *", placeholder="e.g. sustainable fashion, AI, travel…")
        ht_btn = st.button("# Generate 15 Hashtags", use_container_width=True)

    with col2:
        st.markdown("**🏷️ Generated Hashtags**")
        ht_placeholder = st.empty()
        ht_placeholder.markdown('<div class="result-box" style="color:#64748b;font-style:italic;">Hashtags will appear here…</div>', unsafe_allow_html=True)

        if ht_btn:
            if not ht_topic.strip():
                st.error("⚠️ Please enter a topic.")
            else:
                with st.spinner("Generating hashtags…"):
                    data = api_call("/hashtags", {"topic": ht_topic, "platform": ht_platform})
                if "error" in data:
                    st.error(f"❌ {data['error']}")
                else:
                    tags = [t.strip() for t in data["result"].split("\n") if t.strip()]
                    chips = "".join(f'<span class="ht-chip">{t}</span>' for t in tags)
                    ht_placeholder.markdown(f'<div class="result-box">{chips}</div>', unsafe_allow_html=True)
                    st.success(f"✅ {len(tags)} hashtags generated!")
                    st.code(" ".join(tags), language=None)


# ─────────────────────────────────────────────
# 🖼️ IMAGE CAPTION
# ─────────────────────────────────────────────
elif tool == "🖼️ Image Caption":
    st.subheader("🖼️ Image Caption Generator")
    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        cap_platform = st.selectbox("Platform", ["Instagram", "Facebook", "Twitter", "LinkedIn"])
        cap_tone = st.selectbox("Tone", ["Casual", "Professional", "Humorous", "Inspirational", "Promotional"])
        cap_desc = st.text_area(
            "Image Description *",
            height=160,
            placeholder="Describe what's in your image… e.g. A golden sunset over mountain peaks with a silhouette of a hiker reaching the summit"
        )
        cap_btn = st.button("🖼️ Generate Caption", use_container_width=True)

    with col2:
        st.markdown("**✨ Generated Caption**")
        cap_placeholder = st.empty()
        cap_placeholder.markdown('<div class="result-box" style="color:#64748b;font-style:italic;">Caption will appear here…</div>', unsafe_allow_html=True)

        if cap_btn:
            if not cap_desc.strip():
                st.error("⚠️ Please describe your image.")
            else:
                with st.spinner("Generating caption…"):
                    data = api_call("/caption", {"description": cap_desc, "platform": cap_platform, "tone": cap_tone})
                if "error" in data:
                    st.error(f"❌ {data['error']}")
                else:
                    cap_placeholder.markdown(f'<div class="result-box">{data["result"]}</div>', unsafe_allow_html=True)
                    st.success("✅ Caption generated!")
                    st.code(data["result"], language=None)


# ─────────────────────────────────────────────
# Footer
# ─────────────────────────────────────────────
st.divider()
st.markdown("""
<div style="text-align:center;color:#64748b;font-size:0.8rem;padding:0.75rem 0;">
  🤖 Social Media Agent &nbsp;·&nbsp; Powered by <b style="color:#6366f1">IBM WatsonX</b> &nbsp;·&nbsp; Built with Flask + Streamlit
</div>
""", unsafe_allow_html=True)
