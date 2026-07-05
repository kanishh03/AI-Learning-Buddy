"""
styles.py
---------
All visual styling for the AI Learning Buddy app.
No business logic lives here — only CSS.
"""

CUSTOM_CSS = """
<style>

/* ---------- Hide default Streamlit chrome ---------- */
#MainMenu { visibility: hidden; }
footer { visibility: hidden; }
header { visibility: hidden; }

/* ---------- App background ---------- */
.stApp {
    background: linear-gradient(180deg, #050816 0%, #0A1024 45%, #05060D 100%);
    color: white;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* ---------- Fade-in animation ---------- */
@keyframes fadeIn {
    from { opacity: 0; transform: translateY(8px); }
    to   { opacity: 1; transform: translateY(0); }
}
.fade-in { animation: fadeIn .45s ease-out; }

/* ---------- Hero ---------- */
.hero {
    padding: 44px 40px;
    border-radius: 28px;
    background: linear-gradient(135deg, rgba(124,58,237,.28), rgba(37,99,235,.18));
    border: 1px solid rgba(255,255,255,.08);
    text-align: center;
    margin-bottom: 30px;
    backdrop-filter: blur(16px);
    box-shadow: 0 0 40px rgba(124,58,237,.15);
}
.hero h1 {
    font-size: 46px;
    font-weight: 800;
    margin-bottom: 10px;
    background: linear-gradient(90deg, #ffffff, #C4B5FD);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero p {
    font-size: 19px;
    color: #B7C2D0;
    max-width: 640px;
    margin: 0 auto;
}

/* ---------- Section titles ---------- */
.section-title {
    font-size: 24px;
    font-weight: 700;
    margin-top: 10px;
    margin-bottom: 16px;
}

/* ---------- Generic card ---------- */
.card {
    background: #111827;
    padding: 26px;
    border-radius: 24px;
    border: 1px solid rgba(255,255,255,.06);
    box-shadow: 0 15px 35px rgba(0,0,0,.30);
    margin-bottom: 20px;
}

/* ---------- Topic search input ---------- */
.stTextInput input {
    border-radius: 18px;
    background: #0D1424;
    color: white;
    border: 1px solid #2B3655;
    height: 56px;
    font-size: 18px;
    padding-left: 20px;
}
.stTextInput input:focus {
    border: 1px solid #7C3AED;
    box-shadow: 0 0 0 3px rgba(124,58,237,.25);
}

textarea {
    border-radius: 18px !important;
    background: #0D1424 !important;
    color: white !important;
    border: 1px solid #2B3655 !important;
    font-size: 16px !important;
}

/* ---------- Activity cards (implemented as Streamlit buttons) ---------- */
/* Default / unselected activity card */
div[data-testid="baseButton-secondary"] {
    width: 100%;
    height: 92px;
    border-radius: 20px !important;
    border: 1px solid rgba(255,255,255,.08) !important;
    background: #111827 !important;
    color: #D8DEEA !important;
    font-size: 15px !important;
    font-weight: 600 !important;
    white-space: pre-line !important;
    line-height: 1.35 !important;
    transition: all .25s ease !important;
}
div[data-testid="baseButton-secondary"]:hover {
    transform: translateY(-3px);
    border-color: rgba(124,58,237,.45) !important;
    box-shadow: 0 10px 25px rgba(124,58,237,.18);
}

/* Selected activity card */
div[data-testid="baseButton-primary"] {
    width: 100%;
    height: 92px;
    border-radius: 20px !important;
    border: 1px solid rgba(124,58,237,.6) !important;
    background: linear-gradient(135deg, #7C3AED, #2563EB) !important;
    color: white !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    white-space: pre-line !important;
    line-height: 1.35 !important;
    box-shadow: 0 0 28px rgba(124,58,237,.55) !important;
    transition: all .25s ease !important;
}
div[data-testid="baseButton-primary"]:hover {
    transform: translateY(-3px);
}

/* ---------- Generate button (a form submit styled big & bold) ---------- */
.generate-wrapper .stButton > button {
    width: 100%;
    height: 62px;
    border: none;
    border-radius: 18px;
    font-size: 20px;
    font-weight: 700;
    background: linear-gradient(90deg, #7C3AED, #2563EB);
    color: white;
    transition: .3s;
}
.generate-wrapper .stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 25px rgba(124,58,237,.55);
}

/* ---------- Response / history cards ---------- */
.response-card {
    padding: 30px;
    background: #111827;
    border-radius: 24px;
    border: 1px solid rgba(255,255,255,.05);
    margin-top: 6px;
}
.response-meta {
    color: #A5B4FC;
    font-weight: 700;
    font-size: 14px;
    letter-spacing: .3px;
    text-transform: uppercase;
    margin-bottom: 6px;
}
.response-topic {
    color: #F1F5F9;
    font-size: 20px;
    font-weight: 700;
    margin-bottom: 14px;
}
.response-divider {
    border: none;
    border-top: 1px solid rgba(255,255,255,.08);
    margin: 16px 0;
}

/* ---------- Empty state ---------- */
.empty-state {
    text-align: center;
    padding: 50px 20px;
    color: #94A3B8;
}
.empty-state .icon {
    font-size: 54px;
    margin-bottom: 14px;
}
.empty-state .title {
    font-size: 18px;
    font-weight: 600;
    color: #CBD5E1;
    margin-bottom: 6px;
}

/* ---------- Footer ---------- */
.footer {
    text-align: center;
    color: #94A3B8;
    padding: 30px;
    font-size: 15px;
}

/* ---------- Small helper text ---------- */
.hint-text {
    color: #9CA3AF;
    font-size: 13px;
}
/* Normal cursor everywhere */
body,
.stApp,
.card,
.hero,
.response-card,
.section-title,
.footer,
.empty-state{
    cursor: default;
}

/* Text cursor only for inputs */
input,
textarea{
    cursor: text !important;
}

</style>
"""
