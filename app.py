
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os
import json
import re

# =====================================================
# 1. CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="StudyBot | Your AI Learning Companion",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_dotenv()

MODEL = "gpt-6-luna"

# =====================================================
# 2. INITIALIZE SESSION STATE
# =====================================================

defaults = {
    "messages": [],
    "summary": "",
    "quiz": [],
    "quiz_submitted": False,
    "quiz_score": None,
    "study_plan": "",
    "page": "Dashboard"
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# =====================================================
# 3. OPENAI CONNECTION
# =====================================================

@st.cache_resource
def get_client():
    try:
        api_key = st.secrets["OPENAI_API_KEY"]
    except (KeyError, FileNotFoundError):
        api_key = os.getenv("OPENAI_API_KEY")

    return OpenAI(api_key=api_key)

# =====================================================
# 4. PREMIUM UI DESIGN
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --primary: #7456E8;
    --primary-dark: #573BC5;
    --accent: #B39AFF;
    --background: #F7F7FC;
    --surface: #FFFFFF;
    --text: #24233A;
    --muted: #77758E;
    --border: #EBE9F4;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: var(--background);
    color: var(--text);
}

[data-testid="stHeader"] {
    background: transparent;
}

.main .block-container {
    max-width: 1450px;
    padding: 2rem 3rem 3rem 3rem;
}

h1, h2, h3 {
    color: var(--text);
    font-weight: 750;
    letter-spacing: -0.7px;
}

p {
    color: var(--muted);
    line-height: 1.7;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #211D38;
    border-right: 1px solid #302A4B;
}

[data-testid="stSidebar"] * {
    color: #F4F1FF;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: transparent;
    border-radius: 10px;
    padding: 10px 12px;
    transition: 0.2s;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #393153;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #B8B2CF;
}

/* HERO */


/* HERO SECTION IS RENDERED IN THE DASHBOARD BELOW */

/* CARDS */

.feature-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 23px;
    min-height: 174px;
    margin-bottom: 15px;
    box-shadow: 0 5px 18px rgba(48,37,95,0.035);
    transition: all 0.25s ease;
}

.feature-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 13px 30px rgba(48,37,95,0.10);
    border-color: #C9B9FF;
}

.feature-icon {
    font-size: 29px;
    margin-bottom: 13px;
}

.feature-card h3 {
    font-size: 17px;
    margin: 0 0 8px 0;
    color: #30294D;
}

.feature-card p {
    font-size: 13px;
    margin: 0;
    line-height: 1.7;
}

.metric-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 12px;
}

.metric-card .metric-icon {
    font-size: 23px;
}

.metric-card h2 {
    font-size: 24px;
    margin: 8px 0 3px 0;
    color: #4832A7;
}

.metric-card p {
    font-size: 12px;
    margin: 0;
}

/* BUTTONS */


/* PREMIUM BUTTON DESIGN */

.stButton > button {
    background: linear-gradient(135deg, #5133B8, #6845D9);
    color: #FFFFFF !important;
    border: 1px solid #5133B8;
    border-radius: 11px;
    min-height: 45px;
    font-weight: 750;
    font-size: 14px;
    letter-spacing: 0.2px;
    box-shadow: 0 4px 12px rgba(81, 51, 184, 0.22);
    transition: all 0.25s ease;
}

.stButton > button p {
    color: #FFFFFF !important;
    font-weight: 750;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #39218F, #5133B8);
    color: #FFFFFF !important;
    border: 1px solid #39218F;
    box-shadow: 0 6px 16px rgba(57, 33, 143, 0.30);
    transform: translateY(-2px);
}

.stButton > button:focus {
    color: #FFFFFF !important;
    border: 2px solid #B39AFF;
}

/* SIDEBAR TEXT CONTRAST */

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    color: #FFFFFF !important;
    font-weight: 600;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label p {
    color: #FFFFFF !important;
}

/* HEADINGS AND NORMAL TEXT */

h1, h2, h3 {
    color: #292044 !important;
}

p {
    color: #55516B;
}

/* INPUT LABELS */

.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stRadio label {
    color: #30264F !important;
    font-weight: 650;
}


/* INPUTS */

.stTextInput input,
.stTextArea textarea {
    background: white;
    border: 1px solid #E4E0F0;
    border-radius: 11px;
}

.stTextArea textarea {
    padding: 14px;
}

.stSelectbox div[data-baseweb="select"] {
    border-radius: 10px;
}

/* CHAT */

div[data-testid="stChatMessage"] {
    background: white;
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 13px;
    margin-bottom: 10px;
}

/* SECTION */

.section-label {
    color: #7456E8;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.5px;
}

.info-panel {
    background: #F0ECFF;
    border: 1px solid #E1D8FF;
    border-radius: 15px;
    padding: 18px;
}

.footer {
    text-align: center;
    color: #9995AA;
    font-size: 12px;
    padding: 25px;
}

hr {
    border-color: var(--border);
}

/* ===== STUDYBOT FUTURISTIC BACKGROUND ===== */

.stApp {
    background:
        linear-gradient(
            135deg,
            rgba(18, 12, 48, 0.94),
            rgba(39, 25, 91, 0.88),
            rgba(12, 31, 65, 0.93)
        ),
        url("https://images.unsplash.com/photo-1516321318423-f06f85e504b3?auto=format&fit=crop&w=2000&q=85");

    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

/* Main content transparency */

[data-testid="stMain"] {
    background: transparent !important;
}

/* ===== GLASS EFFECT CARDS ===== */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255, 255, 255, 0.09);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border: 1px solid rgba(255, 255, 255, 0.16);
    border-radius: 18px;
    transition: all 0.3s ease;
}

[data-testid="stVerticalBlockBorderWrapper"]:hover {
    transform: translateY(-5px);
    border-color: rgba(174, 145, 255, 0.75);
    box-shadow: 0 12px 35px rgba(0, 0, 0, 0.25);
}

/* ===== INTERACTIVE BUTTONS ===== */

.stButton > button {
    background: linear-gradient(135deg, #7456E8, #3978D8);
    color: white !important;
    border: none;
    border-radius: 12px;
    font-weight: 750;
    transition: all 0.25s ease;
    box-shadow: 0 5px 18px rgba(91, 78, 210, 0.3);
}

.stButton > button:hover {
    transform: translateY(-3px) scale(1.02);
    background: linear-gradient(135deg, #9278FF, #5598F5);
    box-shadow: 0 9px 25px rgba(91, 78, 210, 0.45);
}

/* ===== HEADINGS ===== */

h1, h2, h3 {
    color: #FFFFFF !important;
    font-weight: 800 !important;
}

/* ===== BODY TEXT ===== */

p, label, span {
    color: #E8E5F5;
}

/* ===== INPUT FIELDS ===== */

.stTextInput input,
.stTextArea textarea {
    background: rgba(255, 255, 255, 0.95);
    color: #241A42 !important;
    border-radius: 10px;
}

/* ===== IMAGE HOVER ANIMATION ===== */

img {
    transition: transform 0.35s ease, filter 0.35s ease;
}

img:hover {
    transform: scale(1.025);
    filter: brightness(1.08);
}

/* ===== SMOOTH PAGE APPEARANCE ===== */

.stMainBlockContainer {
    animation: studybotFade 0.7s ease-in-out;
}

@keyframes studybotFade {
    from {
        opacity: 0;
        transform: translateY(12px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}



/* ===== STUDYBOT VISUAL THEME ===== */
.stApp {
    background:
        linear-gradient(125deg, rgba(17, 13, 43, 0.94), rgba(35, 25, 78, 0.91), rgba(13, 37, 68, 0.93)),
        url("https://images.unsplash.com/photo-1516321318423-f06f85e504b3?auto=format&fit=crop&w=2000&q=85");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}
[data-testid="stMain"] { background: transparent !important; }
.main .block-container { padding-top: 2rem; }

/* Hero banner */
.studybot-hero {
    display: grid;
    grid-template-columns: 1.05fr 0.95fr;
    align-items: center;
    gap: 28px;
    padding: 30px;
    margin: 8px 0 28px;
    border: 1px solid rgba(255,255,255,0.20);
    border-radius: 24px;
    background: linear-gradient(120deg, rgba(35,19,79,0.96), rgba(75,48,143,0.92), rgba(25,81,128,0.91));
    box-shadow: 0 18px 48px rgba(0,0,0,0.25);
    overflow: hidden;
}
.studybot-eyebrow { color: #D0C1FF; font-size: 11px; font-weight: 800; letter-spacing: 1.8px; }
.studybot-hero-copy h1 { color: #FFFFFF !important; font-size: clamp(30px, 4vw, 46px); line-height: 1.12; margin: 14px 0; }
.studybot-hero-copy p { color: #E9E4FF !important; font-size: 15px; max-width: 580px; }
.studybot-hero-tags { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 20px; }
.studybot-hero-tags span { color: #FFFFFF; background: rgba(255,255,255,0.13); border: 1px solid rgba(255,255,255,0.18); padding: 7px 11px; border-radius: 30px; font-size: 11px; font-weight: 700; }
.studybot-hero-visual { position: relative; }
.studybot-hero-visual img { width: 100%; height: 250px; object-fit: cover; display: block; border-radius: 17px; border: 1px solid rgba(255,255,255,0.28); }
.studybot-image-caption { color: #FFFFFF; font-size: 10px; font-weight: 800; letter-spacing: 1.2px; margin-top: 10px; text-align: right; }

/* Cards: dark glass surfaces with readable text */
.feature-card, .metric-card, [data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255,255,255,0.10) !important;
    border: 1px solid rgba(255,255,255,0.17) !important;
    border-radius: 18px !important;
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    box-shadow: 0 8px 25px rgba(0,0,0,0.13);
    transition: transform .25s ease, box-shadow .25s ease, border-color .25s ease;
}
.feature-card:hover, .metric-card:hover, [data-testid="stVerticalBlockBorderWrapper"]:hover {
    transform: translateY(-4px);
    border-color: rgba(190,169,255,0.75) !important;
    box-shadow: 0 14px 32px rgba(0,0,0,0.24);
}
.feature-card h3, .metric-card h2 { color: #FFFFFF !important; }
.feature-card p, .metric-card p { color: #E2DDF3 !important; }
.metric-card { padding: 20px; margin-bottom: 12px; }
.metric-card .metric-icon, .feature-icon { font-size: 28px; margin-bottom: 10px; }
.metric-card h2 { font-size: 21px; margin: 8px 0 3px; }
.feature-card { padding: 22px; min-height: 170px; margin-bottom: 14px; }

/* Readable page typography */
h1, h2, h3, h4 { color: #FFFFFF !important; }
p, [data-testid="stMarkdownContainer"] li { color: #E8E5F5; }
.section-label { color: #C8B7FF !important; }
hr { border-color: rgba(255,255,255,0.18) !important; }

/* Sidebar */
[data-testid="stSidebar"] { background: #19152F; border-right: 1px solid #393052; }
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: #C8C1DC !important; }
[data-testid="stSidebar"] [data-testid="stRadio"] label { border-radius: 10px; padding: 8px 10px; }
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover { background: #393153; }

/* Buttons and form controls */
.stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {
    background: linear-gradient(135deg, #7556E8, #3978D8) !important;
    color: #FFFFFF !important;
    border: 1px solid rgba(255,255,255,0.16) !important;
    border-radius: 11px !important;
    min-height: 44px;
    font-weight: 750 !important;
    box-shadow: 0 5px 16px rgba(76,65,180,0.30);
    transition: transform .2s ease, box-shadow .2s ease;
}
.stButton > button p, .stFormSubmitButton > button p, .stDownloadButton > button p { color: #FFFFFF !important; font-weight: 750 !important; }
.stButton > button:hover, .stFormSubmitButton > button:hover, .stDownloadButton > button:hover { transform: translateY(-2px); box-shadow: 0 9px 23px rgba(76,65,180,0.42); }
.stTextInput input, .stTextArea textarea { background: rgba(255,255,255,0.97) !important; color: #241A42 !important; border-radius: 10px !important; }
.stTextInput label, .stTextArea label, .stSelectbox label, .stNumberInput label, .stRadio > label { color: #FFFFFF !important; font-weight: 650 !important; }
[data-testid="stChatMessage"] { background: rgba(255,255,255,0.10); border: 1px solid rgba(255,255,255,0.16); border-radius: 15px; }
.stProgress > div > div { background: linear-gradient(90deg, #7556E8, #49A2E8); }
.footer { color: #C8C1DC !important; }

@media (max-width: 760px) {
    .studybot-hero { grid-template-columns: 1fr; padding: 22px; }
    .studybot-hero-visual img { height: 190px; }
    .main .block-container { padding-left: 1rem; padding-right: 1rem; }
}



/* HIGH-CONTRAST AI CHAT MESSAGES */
[data-testid="stChatMessage"] {
    background: #FFFFFF !important;
    border: 1px solid #D9D3EA !important;
    border-radius: 15px !important;
    color: #241A42 !important;
}
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] li,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] span,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] strong,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] em,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] h1,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] h2,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] h3,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] h4 {
    color: #241A42 !important;
    -webkit-text-fill-color: #241A42 !important;
    opacity: 1 !important;
}
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] a {
    color: #5536B5 !important;
}
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] code {
    color: #241A42 !important;
}

/* HIGH-CONTRAST FENCED CODE BLOCKS (Python, JavaScript, etc.) */
[data-testid="stChatMessage"] pre,
[data-testid="stChatMessage"] pre code,
[data-testid="stChatMessage"] [data-testid="stCode"],
[data-testid="stChatMessage"] [data-testid="stCode"] pre,
[data-testid="stChatMessage"] [data-testid="stCode"] code {
    background: #201D2B !important;
    color: #F8FAFC !important;
    -webkit-text-fill-color: #F8FAFC !important;
    opacity: 1 !important;
    text-shadow: none !important;
}
[data-testid="stChatMessage"] pre code *,
[data-testid="stChatMessage"] [data-testid="stCode"] code * {
    color: #F8FAFC !important;
    -webkit-text-fill-color: #F8FAFC !important;
    opacity: 1 !important;
}
/* Bright syntax colours for common Pygments / Highlight.js token classes */
[data-testid="stChatMessage"] pre .k,
[data-testid="stChatMessage"] pre .kd,
[data-testid="stChatMessage"] pre .kn,
[data-testid="stChatMessage"] pre .ow,
[data-testid="stChatMessage"] pre .hljs-keyword,
[data-testid="stChatMessage"] pre .hljs-literal { color: #C4B5FD !important; -webkit-text-fill-color: #C4B5FD !important; }
[data-testid="stChatMessage"] pre .s,
[data-testid="stChatMessage"] pre .s1,
[data-testid="stChatMessage"] pre .s2,
[data-testid="stChatMessage"] pre .sa,
[data-testid="stChatMessage"] pre .hljs-string { color: #86EFAC !important; -webkit-text-fill-color: #86EFAC !important; }
[data-testid="stChatMessage"] pre .nf,
[data-testid="stChatMessage"] pre .fm,
[data-testid="stChatMessage"] pre .hljs-title,
[data-testid="stChatMessage"] pre .hljs-function { color: #93C5FD !important; -webkit-text-fill-color: #93C5FD !important; }
[data-testid="stChatMessage"] pre .c,
[data-testid="stChatMessage"] pre .c1,
[data-testid="stChatMessage"] pre .cm,
[data-testid="stChatMessage"] pre .hljs-comment { color: #A1A1AA !important; -webkit-text-fill-color: #A1A1AA !important; }
[data-testid="stChatMessage"] pre .m,
[data-testid="stChatMessage"] pre .mi,
[data-testid="stChatMessage"] pre .mf,
[data-testid="stChatMessage"] pre .hljs-number { color: #FCD34D !important; -webkit-text-fill-color: #FCD34D !important; }

/* FINAL BUTTON TEXT VISIBILITY FIX */
.stButton > button,
.stFormSubmitButton > button,
.stDownloadButton > button,
[data-testid="stBaseButton-primary"],
[data-testid="stBaseButton-secondary"] {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    opacity: 1 !important;
    text-shadow: 0 1px 2px rgba(20, 12, 55, 0.35) !important;
}
.stButton > button *,
.stFormSubmitButton > button *,
.stDownloadButton > button *,
[data-testid="stBaseButton-primary"] *,
[data-testid="stBaseButton-secondary"] * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    opacity: 1 !important;
    font-weight: 750 !important;
}
.stButton > button:disabled,
.stFormSubmitButton > button:disabled,
.stDownloadButton > button:disabled {
    color: #F3F0FF !important;
    -webkit-text-fill-color: #F3F0FF !important;
    opacity: 0.8 !important;
}



/* =====================================================
   STUDYBOT MONOCHROME THEME
   Charts and interactive chart visuals are intentionally untouched.
   ===================================================== */

:root {
    --primary: #444444;
    --primary-dark: #222222;
    --accent: #777777;
    --background: #F2F2F2;
    --surface: #FFFFFF;
    --text: #202020;
    --muted: #4A4A4A;
    --border: #D6D6D6;
}

/* Neutral page background */
.stApp {
    background: #F2F2F2 !important;
    color: #202020 !important;
}
[data-testid="stMain"],
[data-testid="stMain"] > div,
.main,
.main .block-container {
    background: #F2F2F2 !important;
}

/* Consistent dark typography */
h1, h2, h3, h4, h5, h6,
p, li, label, span, strong, em,
[data-testid="stMarkdownContainer"],
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
    color: #202020 !important;
    -webkit-text-fill-color: #202020 !important;
}
small, .caption, [data-testid="stCaptionContainer"] {
    color: #555555 !important;
    -webkit-text-fill-color: #555555 !important;
}

/* Neutral sidebar */
[data-testid="stSidebar"] {
    background: #E5E5E5 !important;
    border-right: 1px solid #CFCFCF !important;
}
[data-testid="stSidebar"] *,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] label p {
    color: #202020 !important;
    -webkit-text-fill-color: #202020 !important;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #D5D5D5 !important;
}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #444444 !important;
}

/* Cards and panels */
.feature-card, .metric-card,
.info-panel,
[data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stChatMessage"] {
    background: #FFFFFF !important;
    border: 1px solid #D6D6D6 !important;
    box-shadow: none !important;
    backdrop-filter: none !important;
    -webkit-backdrop-filter: none !important;
    color: #202020 !important;
}
.feature-card:hover, .metric-card:hover,
[data-testid="stVerticalBlockBorderWrapper"]:hover {
    transform: none !important;
    border-color: #B8B8B8 !important;
    box-shadow: none !important;
}
.feature-card h3, .metric-card h2,
.feature-card p, .metric-card p,
.info-panel * {
    color: #202020 !important;
    -webkit-text-fill-color: #202020 !important;
}
.section-label, .studybot-eyebrow {
    color: #444444 !important;
}

/* Neutral hero section, retaining its layout and image */
.studybot-hero {
    background: #E6E6E6 !important;
    border: 1px solid #D0D0D0 !important;
    box-shadow: none !important;
}
.studybot-hero-copy h1,
.studybot-hero-copy p,
.studybot-eyebrow,
.studybot-hero-tags span,
.studybot-image-caption {
    color: #202020 !important;
    -webkit-text-fill-color: #202020 !important;
}
.studybot-hero-tags span {
    background: #F7F7F7 !important;
    border: 1px solid #D0D0D0 !important;
}

/* Remove dark code boxes: code sits naturally within the text flow */
pre, pre code,
[data-testid="stCode"],
[data-testid="stCode"] pre,
[data-testid="stCode"] code,
[data-testid="stChatMessage"] pre,
[data-testid="stChatMessage"] pre code,
[data-testid="stChatMessage"] [data-testid="stCode"],
[data-testid="stChatMessage"] [data-testid="stCode"] pre,
[data-testid="stChatMessage"] [data-testid="stCode"] code {
    background: transparent !important;
    background-color: transparent !important;
    color: #202020 !important;
    -webkit-text-fill-color: #202020 !important;
    text-shadow: none !important;
    box-shadow: none !important;
    border: 0 !important;
    border-radius: 0 !important;
}
pre, [data-testid="stCode"] {
    padding: 0.25rem 0 !important;
    margin: 0.4rem 0 !important;
    white-space: pre-wrap !important;
}
pre *, [data-testid="stCode"] *,
[data-testid="stChatMessage"] pre * {
    background: transparent !important;
    color: #202020 !important;
    -webkit-text-fill-color: #202020 !important;
    opacity: 1 !important;
}
/* Inline code is monochrome too */
code, [data-testid="stMarkdownContainer"] code {
    background: #EEEEEE !important;
    color: #202020 !important;
    -webkit-text-fill-color: #202020 !important;
    border-radius: 3px !important;
}

/* Monochrome buttons and controls */
.stButton > button,
.stFormSubmitButton > button,
.stDownloadButton > button,
[data-testid="stBaseButton-primary"],
[data-testid="stBaseButton-secondary"] {
    background: #E2E2E2 !important;
    color: #202020 !important;
    -webkit-text-fill-color: #202020 !important;
    border: 1px solid #BDBDBD !important;
    box-shadow: none !important;
    text-shadow: none !important;
}
.stButton > button *,
.stFormSubmitButton > button *,
.stDownloadButton > button *,
[data-testid="stBaseButton-primary"] *,
[data-testid="stBaseButton-secondary"] * {
    color: #202020 !important;
    -webkit-text-fill-color: #202020 !important;
}
.stButton > button:hover,
.stFormSubmitButton > button:hover,
.stDownloadButton > button:hover {
    background: #D2D2D2 !important;
    border-color: #999999 !important;
    transform: none !important;
    box-shadow: none !important;
}

/* Inputs */
.stTextInput input, .stTextArea textarea,
[data-baseweb="select"] > div,
[data-testid="stNumberInput"] input {
    background: #FFFFFF !important;
    color: #202020 !important;
    -webkit-text-fill-color: #202020 !important;
    border-color: #BDBDBD !important;
}
.stTextInput label, .stTextArea label,
.stSelectbox label, .stNumberInput label,
.stRadio > label {
    color: #202020 !important;
    -webkit-text-fill-color: #202020 !important;
}
hr { border-color: #D0D0D0 !important; }
.footer { color: #555555 !important; }

/* Preserve chart interactivity and chart colours by not styling chart SVG/canvas elements. */

/* ===== PREMIUM MONOCHROME STUDY BACKGROUND ===== */
/* A subtle photographic canvas is visible on every page. Existing cards,
   typography, buttons, layouts, forms and charts are intentionally retained. */

.stApp {
    background-color: #F2F2F2 !important;
    background-image:
        linear-gradient(
            115deg,
            rgba(244, 244, 244, 0.76) 0%,
            rgba(242, 242, 242, 0.70) 48%,
            rgba(246, 246, 246, 0.80) 100%
        ),
        url("https://images.unsplash.com/photo-1456513080510-7bf3a84b82f8?auto=format&fit=crop&w=2200&q=90&sat=-100") !important;
    background-size: cover, 112% auto !important;
    background-position: center, 48% 48% !important;
    background-repeat: no-repeat !important;
    background-attachment: fixed !important;
    animation: studybot-canvas-drift 42s ease-in-out infinite alternate;
}

/* Important: let the page canvas show through Streamlit's main wrappers.
   White cards and controls retain their existing backgrounds. */
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMain"] > div,
[data-testid="stMainBlockContainer"],
.main,
.main .block-container,
.stMainBlockContainer {
    background: transparent !important;
    background-color: transparent !important;
}

/* Keep the sidebar as the same neutral panel and preserve all click targets. */
[data-testid="stSidebar"] {
    background: #E5E5E5 !important;
}

/* Gentle movement only on the background image; no movement of page content. */
@keyframes studybot-canvas-drift {
    0% {
        background-position: center, 43% 46%;
        background-size: cover, 108% auto;
    }
    100% {
        background-position: center, 57% 54%;
        background-size: cover, 116% auto;
    }
}

@media (max-width: 768px) {
    .stApp {
        background-size: cover, auto 100% !important;
        background-position: center, 55% center !important;
        background-attachment: scroll !important;
    }
}

@media (prefers-reduced-motion: reduce) {
    .stApp {
        animation: none !important;
    }
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 5. AI HELPER
# =====================================================

def ask_ai(prompt, instructions):

    client = get_client()

    response = client.responses.create(
        model=MODEL,
        instructions=instructions,
        input=prompt
    )

    return response.output_text


# =====================================================
# 6. SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:

    st.markdown("""
    <div style="padding:18px 8px 22px;">
        <div style="font-size:35px;">🎓</div>
        <h2 style="color:white!important;margin:5px 0;">
            StudyBot
        </h2>
        <p style="font-size:11px;color:#B8B2CF!important;
        letter-spacing:1.5px;">
            AI LEARNING COMPANION
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    pages = [
        "Dashboard",
        "AI Chat Assistant",
        "Notes Summarizer",
        "Quiz Generator",
        "Exam Preparation",
        "About StudyBot"
    ]

    icons = {
        "Dashboard": "🏠",
        "AI Chat Assistant": "💬",
        "Notes Summarizer": "📝",
        "Quiz Generator": "🧠",
        "Exam Preparation": "🎯",
        "About StudyBot": "ℹ️"
    }

    selected_page = st.radio(
        "NAVIGATION",
        pages,
        index=pages.index(st.session_state.page),
        format_func=lambda x: f"{icons[x]}  {x}",
        label_visibility="visible"
    )

    st.session_state.page = selected_page

    st.markdown("---")

    st.markdown("""
    <div style="background:#302A4B;padding:16px;
    border-radius:13px;margin-top:20px;">
        <div style="font-size:23px;">✨</div>
        <p style="font-weight:700;color:white!important;">
            Keep learning!
        </p>
        <p style="font-size:12px;">
            Small steps today. Big achievements tomorrow.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        "<div style='margin-top:30px;font-size:11px;"
        "color:#A49CBF;'>STUDYBOT • 2026</div>",
        unsafe_allow_html=True
    )


page = st.session_state.page


# =====================================================
# 7. DASHBOARD
# =====================================================

if page == "Dashboard":

    st.markdown("""
    <section class="studybot-hero">
        <div class="studybot-hero-copy">
            <div class="studybot-eyebrow">✦ YOUR PERSONAL AI LEARNING SPACE</div>
            <h1>Learn Smarter.<br>Achieve More.</h1>
            <p>
                Meet your AI-powered learning companion. Understand Computer
                Science concepts, summarize notes, practise quizzes and prepare
                confidently for your examinations.
            </p>
            <div class="studybot-hero-tags">
                <span>✦ AI Tutor</span><span>✦ Smart Notes</span><span>✦ Exam Prep</span>
            </div>
        </div>
        <div class="studybot-hero-visual">
            <img
                src="https://images.unsplash.com/photo-1516321318423-f06f85e504b3?auto=format&fit=crop&w=1100&q=85"
                alt="Student learning with digital technology"
            >
            <div class="studybot-image-caption">YOUR NEXT LEARNING JOURNEY STARTS HERE</div>
        </div>
    </section>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-label">YOUR LEARNING WORKSPACE</div>',
        unsafe_allow_html=True
    )

    st.subheader("Everything you need to learn better.")

    c1, c2, c3 = st.columns(3)

    metrics = [
        ("💬", "AI CHAT", "Ask questions anytime"),
        ("📝", "SMART NOTES", "Summarize study material"),
        ("🧠", "AI QUIZZES", "Test your knowledge")
    ]

    for col, item in zip([c1, c2, c3], metrics):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-icon">{item[0]}</div>
                <h2>{item[1]}</h2>
                <p>{item[2]}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown(
        '<div class="section-label">EXPLORE FEATURES</div>',
        unsafe_allow_html=True
    )

    st.subheader("Your AI-powered learning tools")

    features = [
        ("💬", "AI Chat Assistant",
         "Get clear answers and simple explanations for Computer Science topics."),
        ("📝", "Notes Summarizer",
         "Convert lengthy notes into short, detailed or exam-ready summaries."),
        ("🧠", "Quiz Generator",
         "Generate multiple-choice questions and test your knowledge."),
        ("🎯", "Exam Preparation",
         "Create personalized study schedules for your upcoming examinations.")
    ]

    col1, col2 = st.columns(2)

    for i, (icon, title, description) in enumerate(features):
        col = col1 if i % 2 == 0 else col2

        with col:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{icon}</div>
                <h3>{title}</h3>
                <p>{description}</p>
            </div>
            """, unsafe_allow_html=True)

            if st.button(
                f"Open {title} →",
                key=f"open_{i}",
                use_container_width=True
            ):
                st.session_state.page = title
                st.rerun()

    st.markdown("---")

    st.subheader("💡 Quick learning question")

    quick_question = st.text_input(
        "What would you like to understand today?",
        placeholder="Example: Explain object-oriented programming..."
    )

    if st.button("Ask StudyBot →", use_container_width=True):

        if quick_question.strip():
            st.session_state.quick_question = quick_question
            st.session_state.page = "AI Chat Assistant"
            st.rerun()
        else:
            st.warning("Please enter a question.")


# =====================================================
# 8. AI CHAT ASSISTANT
# =====================================================

elif page == "AI Chat Assistant":

    st.title("💬 AI Chat Assistant")

    st.write(
        "Your personal Computer Science tutor. "
        "Ask anything and learn at your own pace."
    )

    left, right = st.columns([4, 1])

    with right:
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.session_state.pop("quick_question", None)
            st.rerun()

    st.markdown("---")

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input(
        "Ask your Computer Science question..."
    )

    if "quick_question" in st.session_state:
        question = st.session_state.pop("quick_question")

    if question:

        st.session_state.messages.append(
            {"role": "user", "content": question}
        )

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("StudyBot is thinking..."):

                try:

                    answer = ask_ai(
                        st.session_state.messages,
                        "You are StudyBot, a friendly AI tutor "
                        "for college Computer Science students. "
                        "Explain difficult topics using simple "
                        "language, examples and structured steps. "
                        "Keep answers educational and accurate."
                    )

                    st.markdown(answer)

                    st.session_state.messages.append(
                        {"role": "assistant", "content": answer}
                    )

                except Exception as e:
                    st.error(f"Unable to get an answer: {e}")


# =====================================================
# 9. NOTES SUMMARIZER
# =====================================================

elif page == "Notes Summarizer":

    st.title("📝 AI Notes Summarizer")

    st.write(
        "Turn lengthy academic material into organized "
        "and easy-to-understand study notes."
    )

    st.markdown('<div class="info-panel">📚 Paste your notes below. '
                'Choose the style that suits your learning.</div>',
                unsafe_allow_html=True)

    notes = st.text_area(
        "Your study material",
        height=240,
        placeholder="Paste your Computer Science notes here..."
    )

    style = st.selectbox(
        "Summary format",
        [
            "Short Summary",
            "Detailed Explanation",
            "Exam Revision Notes",
            "Important Points",
            "Question and Answer Format"
        ]
    )

    if st.button("✨ Generate Summary", use_container_width=True):

        if notes.strip():

            with st.spinner("StudyBot is analyzing your notes..."):

                try:

                    st.session_state.summary = ask_ai(
                        notes,
                        f"You are an academic notes expert. "
                        f"Create {style}. Use simple language, "
                        "clear headings and bullet points. "
                        "Preserve important information. "
                        "Do not invent facts."
                    )

                except Exception as e:
                    st.error(f"Summary generation failed: {e}")

        else:
            st.warning("Please paste your study notes first.")

    if st.session_state.summary:

        st.markdown("---")
        st.subheader("📖 Your Generated Summary")

        st.markdown(st.session_state.summary)

        st.download_button(
            "⬇️ Download Summary",
            data=st.session_state.summary,
            file_name="StudyBot_Summary.txt",
            mime="text/plain",
            use_container_width=True
        )


# =====================================================
# 10. INTERACTIVE QUIZ GENERATOR
# =====================================================

elif page == "Quiz Generator":

    st.title("🧠 Interactive Quiz Generator")

    st.write(
        "Generate multiple-choice questions, select your answers "
        "and discover your score instantly."
    )

    topic = st.text_input(
        "Enter your topic",
        placeholder="Example: Database Management System"
    )

    c1, c2 = st.columns(2)

    with c1:
        difficulty = st.selectbox(
            "Difficulty level",
            ["Easy", "Medium", "Hard"]
        )

    with c2:
        count = st.selectbox(
            "Number of questions",
            [5, 10, 15]
        )

    if st.button("🚀 Generate Interactive Quiz",
                 use_container_width=True):

        if topic.strip():

            with st.spinner("Creating your questions..."):

                try:

                    raw = ask_ai(
                        f"""
                        Create exactly {count} multiple-choice
                        questions about {topic}.
                        Difficulty: {difficulty}.

                        Return ONLY valid JSON in this format:

                        {{
                          "questions": [
                            {{
                              "question": "Question text",
                              "options": [
                                "Option A",
                                "Option B",
                                "Option C",
                                "Option D"
                              ],
                              "correct_index": 0,
                              "explanation": "Explanation"
                            }}
                          ]
                        }}

                        correct_index must be 0, 1, 2 or 3.
                        Each question must have exactly four options.
                        """,
                        "You are a professional Computer Science "
                        "quiz creator. Return valid JSON only, "
                        "without markdown code fences."
                    )

                    cleaned = re.sub(
                        r"^```(?:json)?\s*|\s*```$",
                        "",
                        raw.strip(),
                        flags=re.IGNORECASE
                    )

                    data = json.loads(cleaned)
                    questions = data["questions"]

                    valid = (
                        len(questions) == count
                        and all(
                            isinstance(q.get("question"), str)
                            and isinstance(q.get("options"), list)
                            and len(q["options"]) == 4
                            and isinstance(q.get("correct_index"), int)
                            and 0 <= q["correct_index"] < 4
                            for q in questions
                        )
                    )

                    if not valid:
                        raise ValueError("The generated quiz format was invalid.")

                    st.session_state.quiz = questions
                    st.session_state.quiz_submitted = False
                    st.session_state.quiz_score = None

                except Exception as e:
                    st.error(f"Quiz generation failed: {e}")

        else:
            st.warning("Please enter a topic first.")

    if st.session_state.quiz:

        st.markdown("---")
        st.subheader("📋 Your Interactive Practice Test")

        if not st.session_state.quiz_submitted:

            with st.form("quiz_answer_form"):

                answers = []

                for i, q in enumerate(st.session_state.quiz):

                    st.markdown(f"**Question {i+1}. {q['question']}**")

                    selected = st.radio(
                        "Choose your answer:",
                        q["options"],
                        index=None,
                        key=f"quiz_answer_{i}"
                    )

                    answers.append(selected)

                    st.markdown("---")

                submitted = st.form_submit_button(
                    "Submit My Answers",
                    use_container_width=True
                )

                if submitted:

                    score = 0

                    for q, answer in zip(
                        st.session_state.quiz, answers
                    ):

                        correct = q["options"][q["correct_index"]]

                        if answer == correct:
                            score += 1

                    st.session_state.quiz_score = score
                    st.session_state.quiz_answers = answers
                    st.session_state.quiz_submitted = True
                    st.rerun()

        else:

            score = st.session_state.quiz_score
            total = len(st.session_state.quiz)

            percentage = (score / total) * 100

            st.markdown(f"""
            <div class="hero">
                <div class="hero-label">YOUR QUIZ RESULTS</div>
                <h1>{score} / {total}</h1>
                <p>You scored {percentage:.0f}% on this practice test.</p>
            </div>
            """, unsafe_allow_html=True)

            if percentage >= 80:
                st.success("Excellent work! You have a strong understanding.")
            elif percentage >= 50:
                st.info("Good effort! Keep practicing to improve.")
            else:
                st.warning("Keep learning! Review the explanations below.")

            st.progress(int(percentage))

            for i, q in enumerate(st.session_state.quiz):

                answer = st.session_state.quiz_answers[i]
                correct = q["options"][q["correct_index"]]

                st.markdown(f"**{i+1}. {q['question']}**")

                if answer == correct:
                    st.success(f"Correct: {correct}")
                else:
                    st.error(f"Your answer: {answer or 'Not answered'}")
                    st.info(f"Correct answer: {correct}")

                st.write(f"Explanation: {q['explanation']}")
                st.markdown("---")

            if st.button("🔄 Try Another Quiz", use_container_width=True):

                st.session_state.quiz = []
                st.session_state.quiz_submitted = False
                st.session_state.quiz_score = None
                st.rerun()


# =====================================================
# 11. EXAM PREPARATION
# =====================================================

elif page == "Exam Preparation":

    st.title("🎯 AI Exam Preparation")

    st.write(
        "Build a practical study schedule and prepare "
        "confidently for your examinations."
    )

    subject = st.text_input(
        "Examination subject",
        placeholder="Example: Computer Networks"
    )

    c1, c2 = st.columns(2)

    with c1:
        days = st.number_input(
            "Days remaining",
            min_value=1,
            max_value=90,
            value=7
        )

    with c2:
        hours = st.number_input(
            "Study hours per day",
            min_value=1,
            max_value=16,
            value=3
        )

    level = st.selectbox(
        "Your preparation level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    if st.button("📅 Create My Study Plan",
                 use_container_width=True):

        if subject.strip():

            with st.spinner("Building your personalized plan..."):

                try:

                    st.session_state.study_plan = ask_ai(
                        f"""
                        Create a {days}-day study plan for {subject}.
                        The student has {hours} hours per day.
                        Preparation level: {level}.

                        Include:
                        - Daily topics
                        - Study timetable
                        - Important concepts
                        - Revision periods
                        - Practice questions
                        - Breaks and rest
                        - Final exam preparation tips
                        """,
                        "You are an experienced Computer Science "
                        "academic mentor. Create realistic and "
                        "well-organized study schedules."
                    )

                except Exception as e:
                    st.error(f"Study plan generation failed: {e}")

        else:
            st.warning("Please enter your examination subject.")

    if st.session_state.study_plan:

        st.markdown("---")
        st.subheader("📚 Your Personalized Study Plan")

        st.markdown(st.session_state.study_plan)

        st.download_button(
            "⬇️ Download Study Plan",
            data=st.session_state.study_plan,
            file_name="StudyBot_Study_Plan.txt",
            mime="text/plain",
            use_container_width=True
        )


# =====================================================
# 12. ABOUT STUDYBOT
# =====================================================

elif page == "About StudyBot":

    st.markdown("""
    <div class="hero">
        <div class="hero-label">ABOUT STUDYBOT</div>
        <h1>Education Meets Artificial Intelligence ✨</h1>
        <p>
            StudyBot is an AI-powered learning platform
            designed to make Computer Science education
            simpler, smarter and more accessible.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Our Mission")

    st.write(
        "Our mission is to help college students understand "
        "complex academic subjects through personalized AI assistance."
    )

    st.markdown("---")

    st.subheader("Technology Stack")

    technologies = [
        ("🐍", "Python", "Application programming"),
        ("🌐", "Streamlit", "Interactive web interface"),
        ("🤖", "OpenAI API", "AI-powered intelligence"),
        ("🔐", "python-dotenv", "Secure API key management")
    ]

    for icon, name, description in technologies:

        st.markdown(f"""
        <div class="feature-card" style="min-height:90px;">
            <div style="font-size:22px;">{icon}</div>
            <h3>{name}</h3>
            <p>{description}</p>
        </div>
        """, unsafe_allow_html=True)

    st.info(
        "StudyBot – Empowering Computer Science Students Through AI."
    )


# =====================================================
# 13. FOOTER
# =====================================================

st.markdown("""
<div class="footer">
    🎓 StudyBot | AI-Powered Learning Assistant
    <br>
    Learn Smarter • Practice Better • Achieve More
</div>
""", unsafe_allow_html=True)
