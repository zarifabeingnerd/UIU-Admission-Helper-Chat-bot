import streamlit as st
import datetime
from dotenv import load_dotenv

load_dotenv()

UIU_LOGO = "https://uiu.ac.bd/wp-content/uploads/2023/10/header-logo.png"

st.set_page_config(
    page_title="UIU Admission Helper",
    page_icon=UIU_LOGO,
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    background-color: #080808 !important;
    font-family: 'Inter', sans-serif !important;
    color: #E0E0E0 !important;
}
[data-testid="stHeader"]     { background: transparent !important; }
[data-testid="stToolbar"]    { display: none !important; }
[data-testid="stDecoration"] { display: none !important; }
footer                       { display: none !important; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #0C0C0C !important;
    border-right: 1px solid #1A1A1A !important;
}
[data-testid="stSidebar"] > div:first-child { padding: 0 !important; }
[data-testid="stSidebar"] a { text-decoration: none !important; }

.sb-logo {
    padding: 28px 22px 22px;
    border-bottom: 1px solid #1A1A1A;
}
.sb-logo img { width: 130px; display: block; }
.sb-logo-sub {
    font-size: 9px; font-weight: 600; letter-spacing: 3px;
    color: #F47F20; text-transform: uppercase;
    margin-top: 12px; padding-top: 12px;
    border-top: 1px solid #1A1A1A;
}

.sb-section { padding: 20px 22px 12px; border-bottom: 1px solid #111; }
.sb-section-label {
    font-size: 9px; font-weight: 700; letter-spacing: 2px;
    color: #383838; text-transform: uppercase; margin-bottom: 12px;
}

/* Link rows */
.sb-link {
    display: flex; align-items: center; justify-content: space-between;
    padding: 10px 0;
    border-bottom: 1px solid #111;
    text-decoration: none !important;
    cursor: pointer;
    transition: all 0.15s;
    group: true;
}
.sb-link:last-child { border-bottom: none; }
.sb-link-left { display: flex; align-items: center; gap: 12px; }
.sb-link-bar {
    width: 3px; height: 16px;
    background: #1E1E1E;
    border-radius: 2px;
    transition: background 0.15s;
    flex-shrink: 0;
}
.sb-link:hover .sb-link-bar { background: #F47F20; }
.sb-link-label {
    font-size: 13px; font-weight: 400; color: #888;
    transition: color 0.15s;
}
.sb-link:hover .sb-link-label { color: #FFFFFF; }
.sb-link-arrow {
    font-size: 11px; color: #2A2A2A; font-weight: 300;
    transition: color 0.15s;
}
.sb-link:hover .sb-link-arrow { color: #F47F20; }

/* Stats grid */
.sb-stats { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
.sb-stat {
    background: #111; border: 1px solid #1A1A1A;
    border-radius: 8px; padding: 12px 14px;
}
.sb-stat-val { font-size: 20px; font-weight: 700; color: #F47F20; line-height: 1; }
.sb-stat-key { font-size: 10px; color: #444; font-weight: 500; margin-top: 5px; letter-spacing: 0.3px; }

/* Contact */
.sb-contact { padding: 20px 22px 22px; }
.sb-contact-label {
    font-size: 9px; font-weight: 700; letter-spacing: 2px;
    color: #383838; text-transform: uppercase; margin-bottom: 14px;
}
.sb-contact-row {
    display: flex; flex-direction: column; gap: 2px; margin-bottom: 12px;
}
.sb-contact-key { font-size: 9px; color: #383838; letter-spacing: 1px; text-transform: uppercase; font-weight: 600; }
.sb-contact-val { font-size: 13px; color: #888; font-weight: 400; }
.sb-contact-val a { color: #F47F20 !important; text-decoration: none !important; }

/* Clear button */
[data-testid="stSidebar"] [data-testid="stButton"] button {
    background: transparent !important;
    color: #383838 !important;
    border: 1px solid #1A1A1A !important;
    border-radius: 6px !important;
    font-size: 11px !important;
    font-weight: 500 !important;
    letter-spacing: 0.5px !important;
    padding: 8px !important;
    transition: all 0.15s !important;
}
[data-testid="stSidebar"] [data-testid="stButton"] button:hover {
    color: #E24B4A !important;
    border-color: #3A1A1A !important;
}

/* ── Main ── */
.main .block-container {
    max-width: 800px !important;
    padding: 0 2rem 2rem !important;
    margin: 0 auto !important;
}

/* ── Header ── */
.uiu-header {
    background: #0C0C0C;
    border: 1px solid #161616;
    border-bottom: 2px solid #F47F20;
    border-radius: 12px 12px 0 0;
    padding: 20px 26px;
    display: flex; align-items: center; gap: 20px;
}
.uiu-header img { height: 38px; opacity: 0.95; }
.hdr-sep { width: 1px; height: 32px; background: #1E1E1E; }
.hdr-text { flex: 1; }
.hdr-title {
    font-size: 15px; font-weight: 600; color: #FFF;
    letter-spacing: 0.2px; margin: 0 0 2px;
}
.hdr-sub { font-size: 11px; color: #444; letter-spacing: 0.3px; margin: 0; }
.hdr-right { display: flex; align-items: center; gap: 10px; }
.hdr-tag {
    font-size: 10px; font-weight: 600; letter-spacing: 1.5px;
    text-transform: uppercase; color: #F47F20;
    border: 1px solid #2A1800; padding: 4px 10px;
    border-radius: 4px; background: #0F0800;
}
.hdr-status {
    display: flex; align-items: center; gap: 6px;
    font-size: 10px; font-weight: 600; letter-spacing: 1px;
    text-transform: uppercase; color: #3A7A52;
}
.status-dot {
    width: 6px; height: 6px; background: #3A7A52;
    border-radius: 50%; animation: blink 2.5s infinite;
}
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:0.2} }

/* ── Chat ── */
.chat-area {
    background: #080808;
    border: 1px solid #111; border-top: none; border-bottom: none;
    padding: 28px 26px 18px; min-height: 460px;
}

.msg-row { display: flex; gap: 14px; margin-bottom: 24px; }
.msg-row.user { flex-direction: row-reverse; }

.msg-icon {
    width: 32px; height: 32px; border-radius: 8px;
    display: flex; align-items: center; justify-content: center;
    flex-shrink: 0; margin-top: 3px;
    font-size: 12px; font-weight: 700; letter-spacing: 0.5px;
}
.icon-bot { background: #F47F20; color: #fff; }
.icon-user { background: #141414; border: 1px solid #222; color: #666; font-size: 11px; }

.msg-col { max-width: 76%; display: flex; flex-direction: column; gap: 5px; }
.msg-row.user .msg-col { align-items: flex-end; }
.msg-who { font-size: 10px; font-weight: 600; letter-spacing: 1px; text-transform: uppercase; color: #333; }
.msg-row.user .msg-who { color: #5A3010; }

.msg-bbl {
    padding: 14px 18px; border-radius: 12px;
    font-size: 13.5px; line-height: 1.75; font-weight: 400;
}
.bbl-bot {
    background: #0F0F0F; border: 1px solid #1A1A1A;
    border-top-left-radius: 3px; color: #C8C8C8;
}
.bbl-user {
    background: #F47F20; border-top-right-radius: 3px;
    color: #fff; box-shadow: 0 4px 20px rgba(244,127,32,0.2);
}
.msg-time { font-size: 10px; color: #282828; letter-spacing: 0.3px; }

/* Typing */
.typing-row { display: flex; gap: 14px; margin-bottom: 20px; }
.typing-bbl {
    background: #0F0F0F; border: 1px solid #1A1A1A;
    border-radius: 12px; border-top-left-radius: 3px;
    padding: 16px 20px; display: flex; align-items: center; gap: 5px;
}
.td { width: 5px; height: 5px; background: #F47F20; border-radius: 50%; animation: td 1.3s infinite; }
.td:nth-child(2) { animation-delay: 0.18s; }
.td:nth-child(3) { animation-delay: 0.36s; }
@keyframes td { 0%,80%,100%{opacity:0.15;transform:translateY(0)} 40%{opacity:1;transform:translateY(-3px)} }

/* Chips */
.chips-area {
    background: #0A0A0A; border: 1px solid #111;
    border-top: 1px solid #141414; border-bottom: none;
    padding: 16px 26px;
}
.chips-lbl { font-size: 9px; font-weight: 700; letter-spacing: 2px; color: #333; text-transform: uppercase; margin-bottom: 12px; }
.chips-grid { display: flex; flex-wrap: wrap; gap: 8px; }
.chip {
    background: transparent; border: 1px solid #1E1E1E; color: #555;
    padding: 7px 16px; border-radius: 4px; font-size: 12px; font-weight: 500;
    cursor: pointer; font-family: 'Inter', sans-serif; letter-spacing: 0.2px;
    transition: all 0.15s;
}
.chip:hover { border-color: #F47F20; color: #F47F20; background: #0F0800; }

/* Input */
.input-area {
    background: #0A0A0A; border: 1px solid #111;
    border-top: 1px solid #141414;
    border-radius: 0 0 12px 12px; padding: 16px 26px 20px;
}
[data-testid="stTextInput"] > div {
    background: #0F0F0F !important; border: 1px solid #1E1E1E !important; border-radius: 8px !important;
}
[data-testid="stTextInput"] > div:focus-within {
    border-color: #F47F20 !important; box-shadow: none !important;
}
[data-testid="stTextInput"] input {
    color: #DDD !important; font-size: 13.5px !important;
    background: transparent !important; padding: 11px 16px !important;
    font-family: 'Inter', sans-serif !important; font-weight: 400 !important;
}
[data-testid="stTextInput"] input::placeholder { color: #2E2E2E !important; }

[data-testid="stButton"] button {
    background: #F47F20 !important; color: #fff !important;
    border: none !important; border-radius: 8px !important;
    padding: 10px 20px !important; font-weight: 600 !important;
    font-size: 12px !important; letter-spacing: 0.5px !important;
    font-family: 'Inter', sans-serif !important;
}
[data-testid="stButton"] button:hover { background: #D96E18 !important; }

.err-box {
    background: #0E0808; border: 1px solid #2A1212; border-left: 2px solid #C03030;
    border-radius: 8px; padding: 14px 16px; font-size: 13px; color: #C08080; margin: 12px 0;
}
.inf-box {
    background: #0A0C10; border: 1px solid #141820; border-left: 2px solid #F47F20;
    border-radius: 8px; padding: 14px 16px; font-size: 13px; color: #6878A0; margin: 12px 0; line-height: 2;
}

::-webkit-scrollbar { width: 3px; }
::-webkit-scrollbar-track { background: #080808; }
::-webkit-scrollbar-thumb { background: #1A1A1A; border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: #F47F20; }

/* Always show sidebar toggle */
[data-testid="collapsedControl"] {
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;
    position: fixed !important;
    top: 50% !important;
    left: 0 !important;
    z-index: 999 !important;
    background: #141414 !important;
    border: 1px solid #2A2A2A !important;
    border-left: none !important;
    border-radius: 0 6px 6px 0 !important;
    padding: 10px 6px !important;
    cursor: pointer !important;
}
[data-testid="collapsedControl"]:hover {
    background: #1E1E1E !important;
    border-color: #F47F20 !important;
}
[data-testid="collapsedControl"] svg {
    fill: #F47F20 !important;
}
[data-testid="stSidebarCollapseButton"] { 
    display: none !important; }            

</style>
""", unsafe_allow_html=True)

#Session state 
for k, v in [("messages",[]),("chain",None),("chain_error",None),("input_key",0),("is_typing",False)]:
    if k not in st.session_state: st.session_state[k] = v

@st.cache_resource(show_spinner=False)
def load_chain():
    from rag import get_chain
    return get_chain()

if st.session_state.chain is None and st.session_state.chain_error is None:
    try:    st.session_state.chain = load_chain()
    except Exception as e: st.session_state.chain_error = str(e)

def now(): return datetime.datetime.now().strftime("%H:%M")

# Sidebar
with st.sidebar:
    st.markdown(f"""
    <div class="sb-logo">
        <img src="{UIU_LOGO}" alt="UIU">
        <div class="sb-logo-sub">Admission Helper</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sb-section">
        <div class="sb-section-label">Quick Links</div>
        <a class="sb-link" href="https://admission.uiu.ac.bd" target="_blank">
            <div class="sb-link-left">
                <div class="sb-link-bar"></div>
                <span class="sb-link-label">Apply Online</span>
            </div>
            <span class="sb-link-arrow">↗</span>
        </a>
        <a class="sb-link" href="https://www.uiu.ac.bd/admission/admission-requirements/" target="_blank">
            <div class="sb-link-left">
                <div class="sb-link-bar"></div>
                <span class="sb-link-label">Admission Requirements</span>
            </div>
            <span class="sb-link-arrow">↗</span>
        </a>
        <a class="sb-link" href="https://www.uiu.ac.bd/admission/tuition-fees-payment-policies/tuition-fees-waiver/" target="_blank">
            <div class="sb-link-left">
                <div class="sb-link-bar"></div>
                <span class="sb-link-label">Tuition Fees & Waiver</span>
            </div>
            <span class="sb-link-arrow">↗</span>
        </a>
        <a class="sb-link" href="https://www.uiu.ac.bd/admission/admission-notice/" target="_blank">
            <div class="sb-link-left">
                <div class="sb-link-bar"></div>
                <span class="sb-link-label">Admission Dates</span>
            </div>
            <span class="sb-link-arrow">↗</span>
        </a>
        <a class="sb-link" href="https://www.uiu.ac.bd/admission/faq/" target="_blank">
            <div class="sb-link-left">
                <div class="sb-link-bar"></div>
                <span class="sb-link-label">Official FAQ</span>
            </div>
            <span class="sb-link-arrow">↗</span>
        </a>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sb-section">
        <div class="sb-section-label">At a Glance</div>
        <div class="sb-stats">
            <div class="sb-stat">
                <div class="sb-stat-val">12+</div>
                <div class="sb-stat-key">Programs</div>
            </div>
            <div class="sb-stat">
                <div class="sb-stat-val">3</div>
                <div class="sb-stat-key">Intakes / Year</div>
            </div>
            <div class="sb-stat">
                <div class="sb-stat-val">2003</div>
                <div class="sb-stat-key">Established</div>
            </div>
            <div class="sb-stat">
                <div class="sb-stat-val">7K+</div>
                <div class="sb-stat-key">Students</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sb-contact">
        <div class="sb-contact-label">Contact</div>
        <div class="sb-contact-row">
            <span class="sb-contact-key">Email</span>
            <span class="sb-contact-val"><a href="mailto:admission@uiu.ac.bd">admission@uiu.ac.bd</a></span>
        </div>
        <div class="sb-contact-row">
            <span class="sb-contact-key">Phone</span>
            <span class="sb-contact-val">+880 9604-848848</span>
        </div>
        <div class="sb-contact-row">
            <span class="sb-contact-key">Hours</span>
            <span class="sb-contact-val">Sat – Thu &nbsp; 9:00 – 17:00</span>
        </div>
        <div class="sb-contact-row">
            <span class="sb-contact-key">Location</span>
            <span class="sb-contact-val">Madani Ave, Badda, Dhaka</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.input_key += 1
        st.rerun()

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="uiu-header">
    <div class="hdr-text">
        <p class="hdr-title">Admission Helper</p>
        <p class="hdr-sub">United International University</p>
    </div>
    <div class="hdr-right">
        <div class="hdr-tag">AI Powered</div>
        <div class="hdr-status"><div class="status-dot"></div>Live</div>
    </div>
</div>
""", unsafe_allow_html=True)

# Chat
chat_html = '<div class="chat-area">'

if st.session_state.chain_error:
    chat_html += f"""
    <div class="err-box"><strong>Setup required</strong><br>{st.session_state.chain_error}</div>
    <div class="inf-box">
        1. Add your Gemini API key to <code>rag.py</code><br>
        2. Run <code>python3 ingest.py</code><br>
        3. Restart: <code>streamlit run app.py</code>
    </div>"""

elif not st.session_state.messages:
    chat_html += """
    <div class="msg-row">
        <div class="msg-icon icon-bot">UIU</div>
        <div class="msg-col">
            <div class="msg-who">Assistant</div>
            <div class="msg-bbl bbl-bot">
                Welcome. I'm the UIU Admission Helper — your guide to everything about admissions at United International University.<br><br>
                I can assist with program requirements, tuition fees, scholarships, intake schedules, and the application process.<br><br>
                How can I help you today?
            </div>
            <div class="msg-time">Now</div>
        </div>
    </div>"""
else:
    for msg in st.session_state.messages:
        role, content, ts = msg["role"], msg["content"], msg.get("time","")
        if role == "user":
            chat_html += f"""
            <div class="msg-row user">
                <div class="msg-icon icon-user">You</div>
                <div class="msg-col">
                    <div class="msg-who">You</div>
                    <div class="msg-bbl bbl-user">{content}</div>
                    <div class="msg-time">{ts}</div>
                </div>
            </div>"""
        else:
            chat_html += f"""
            <div class="msg-row">
                <div class="msg-icon icon-bot">UIU</div>
                <div class="msg-col">
                    <div class="msg-who">Assistant</div>
                    <div class="msg-bbl bbl-bot">{content}</div>
                    <div class="msg-time">{ts}</div>
                </div>
            </div>"""

if st.session_state.is_typing:
    chat_html += """
    <div class="typing-row">
        <div class="msg-icon icon-bot">UIU</div>
        <div class="typing-bbl">
            <div class="td"></div><div class="td"></div><div class="td"></div>
        </div>
    </div>"""

chat_html += "</div>"
st.markdown(chat_html, unsafe_allow_html=True)

#Chips 
CHIPS = [
    "CSE admission requirements",
    "Tuition fees",
    "Available scholarships",
    "Upcoming intake dates",
    "Required documents",
    "Credit transfer policy",
]

if not st.session_state.messages and not st.session_state.chain_error:
    st.markdown('<div class="chips-area"><div class="chips-lbl">Suggested questions</div>', unsafe_allow_html=True)
    cols = st.columns(3)
    for i, q in enumerate(CHIPS):
        with cols[i % 3]:
            if st.button(q, key=f"chip_{i}", use_container_width=True):
                st.session_state.messages.append({"role":"user","content":q,"time":now()})
                st.session_state.is_typing = True
                st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

#Input
st.markdown('<div class="input-area">', unsafe_allow_html=True)
col1, col2 = st.columns([5,1])
with col1:
    user_input = st.text_input(
        label="", placeholder="Type your question...",
        key=f"ui_{st.session_state.input_key}", label_visibility="collapsed",
    )
with col2:
    send = st.button("Send", use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

#Typing handler 
if st.session_state.is_typing and st.session_state.chain:
    last = next((m["content"] for m in reversed(st.session_state.messages) if m["role"]=="user"), None)
    if last:
        try:    answer = st.session_state.chain.invoke(last)
        except Exception as e: answer = f"An error occurred: {e}"
        st.session_state.messages.append({"role":"assistant","content":answer,"time":now()})
    st.session_state.is_typing = False
    st.rerun()

#Send handler 
if (send or user_input) and user_input.strip() and st.session_state.chain:
    st.session_state.messages.append({"role":"user","content":user_input.strip(),"time":now()})
    st.session_state.input_key += 1
    st.session_state.is_typing = True
    st.rerun()

#Footer 
st.markdown("""
<div style="text-align:center;margin-top:20px;">
    <p style="font-size:10px;color:#888888;letter-spacing:0.5px;margin:0;">
        UIU ADMISSION HELPER &nbsp;&nbsp;·&nbsp;&nbsp;
        <a href="mailto:admission@uiu.ac.bd" style="color:#F47F20;text-decoration:none;">admission@uiu.ac.bd</a>
        &nbsp;&nbsp;·&nbsp;&nbsp;
        <a href="https://www.uiu.ac.bd" target="_blank" style="color:#F47F20;text-decoration:none;">uiu.ac.bd</a>
    </p>
</div>
""", unsafe_allow_html=True)