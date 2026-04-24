"""Streamlit chat UI for the Arabic AI Agent."""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import streamlit as st
from dotenv import load_dotenv
from app.agent import ArabicAgent

load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

st.set_page_config(
    page_title="Arabic AI Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- Custom CSS ---
st.markdown("""
<style>
/* Global */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Hide default Streamlit branding */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* RTL support */
.rtl-text {
    direction: rtl;
    text-align: right;
    font-size: 1.05em;
    line-height: 1.8;
}

/* Chat container */
.stChatMessage {
    border-radius: 12px !important;
    padding: 12px 16px !important;
    margin-bottom: 8px !important;
}

/* Tool trace cards */
.tool-card {
    background: linear-gradient(135deg, #1a1d29 0%, #252836 100%);
    border-radius: 10px;
    padding: 14px 18px;
    margin: 6px 0;
    border-left: 4px solid #6C63FF;
    font-size: 0.85em;
    transition: transform 0.2s ease;
}
.tool-card:hover {
    transform: translateX(4px);
}
.tool-card .tool-name {
    color: #6C63FF;
    font-weight: 600;
    font-size: 0.95em;
    margin-bottom: 6px;
}
.tool-card .tool-args {
    color: #64B5F6;
    font-size: 0.85em;
}
.tool-card .tool-result {
    color: #81C784;
    font-size: 0.85em;
    margin-top: 4px;
    padding-top: 6px;
    border-top: 1px solid rgba(255,255,255,0.05);
}

/* Sidebar styling */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #12141D 0%, #1A1D29 100%);
}

.sidebar-header {
    text-align: center;
    padding: 20px 0 10px 0;
}
.sidebar-header h1 {
    font-size: 1.6em;
    margin: 0;
    background: linear-gradient(135deg, #6C63FF, #48CFCB);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 700;
}
.sidebar-header p {
    color: #888;
    font-size: 0.8em;
    margin-top: 4px;
}

/* Tool badges */
.tool-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(108, 99, 255, 0.1);
    border: 1px solid rgba(108, 99, 255, 0.2);
    border-radius: 20px;
    padding: 6px 14px;
    margin: 4px;
    font-size: 0.82em;
    color: #B8B4FF;
    transition: all 0.2s ease;
}
.tool-badge:hover {
    background: rgba(108, 99, 255, 0.2);
    border-color: rgba(108, 99, 255, 0.4);
}

/* Welcome card */
.welcome-card {
    background: linear-gradient(135deg, #1a1d29 0%, #252836 100%);
    border-radius: 16px;
    padding: 40px;
    text-align: center;
    margin: 40px auto;
    max-width: 600px;
    border: 1px solid rgba(108, 99, 255, 0.15);
}
.welcome-card h2 {
    font-size: 1.8em;
    margin-bottom: 8px;
    background: linear-gradient(135deg, #6C63FF, #48CFCB);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.welcome-card p {
    color: #999;
    font-size: 0.95em;
    line-height: 1.6;
}
.example-chips {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 8px;
    margin-top: 20px;
}
.example-chip {
    background: rgba(108, 99, 255, 0.08);
    border: 1px solid rgba(108, 99, 255, 0.2);
    border-radius: 20px;
    padding: 8px 16px;
    font-size: 0.82em;
    color: #B8B4FF;
}

/* Status indicator */
.status-dot {
    display: inline-block;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #4CAF50;
    margin-right: 6px;
    animation: pulse 2s infinite;
}
@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.5; }
}
</style>
""", unsafe_allow_html=True)

# --- Load API key from backend ---
api_key = os.getenv("OPENAI_API_KEY", "")

# --- Sidebar ---
with st.sidebar:
    st.markdown("""
    <div class="sidebar-header">
        <h1>🤖 Arabic AI Agent</h1>
        <p>Bilingual Assistant with Tool Calling</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    model = st.selectbox("🧠 Model", ["gpt-4o-mini", "gpt-4o", "gpt-3.5-turbo"],
                         help="Choose the AI model to use")
    show_traces = st.toggle("🔧 Show tool traces", value=True,
                            help="Display tool call details in responses")

    st.markdown("---")
    st.markdown("**🛠️ Available Tools**")
    st.markdown("""
    <div style="display: flex; flex-wrap: wrap; gap: 4px;">
        <span class="tool-badge">🔍 Web Search</span>
        <span class="tool-badge">🌐 Translation</span>
        <span class="tool-badge">📝 Summarize</span>
        <span class="tool-badge">🌤️ Weather</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # Status indicator
    if api_key:
        st.markdown('<span class="status-dot"></span> **Connected**',
                    unsafe_allow_html=True)
    else:
        st.markdown("🔴 **API key not configured**")

    st.markdown("")
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.agent = None
        st.rerun()

    st.markdown("---")
    st.caption("Built with OpenAI Function Calling")

# --- Initialize agent ---
if "agent" not in st.session_state or st.session_state.agent is None:
    if api_key:
        st.session_state.agent = ArabicAgent(api_key=api_key, model=model)
    else:
        st.session_state.agent = None

if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Welcome screen when no messages ---
if not st.session_state.messages:
    st.markdown("""
    <div class="welcome-card">
        <h2>مرحباً 👋</h2>
        <p>I'm your bilingual AI assistant. I can search the web, translate between
        Arabic and English, summarize text, and check the weather — all through
        natural conversation.</p>
        <div class="example-chips">
            <span class="example-chip">ما هو الطقس في دبي؟</span>
            <span class="example-chip">Translate "مرحبا" to English</span>
            <span class="example-chip">Search for Python 3.14 features</span>
            <span class="example-chip">لخص لي هذا النص</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

# --- Display chat history ---
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        text = msg["content"]
        if any("\u0600" <= c <= "\u06FF" for c in text):
            st.markdown(f'<div class="rtl-text">{text}</div>',
                        unsafe_allow_html=True)
        else:
            st.markdown(text)

        if show_traces and msg.get("tool_calls"):
            with st.expander("🔧 Tool Calls", expanded=False):
                for tc in msg["tool_calls"]:
                    result_preview = tc["result"][:200]
                    st.markdown(
                        f'<div class="tool-card">'
                        f'<div class="tool-name">🛠️ {tc["tool"]}</div>'
                        f'<div class="tool-args">📥 {tc["args"]}</div>'
                        f'<div class="tool-result">📤 {result_preview}</div>'
                        f'</div>',
                        unsafe_allow_html=True,
                    )

# --- Chat input ---
if prompt := st.chat_input("اكتب رسالتك هنا... / Type your message here..."):
    if not api_key:
        st.error("⚠️ API key not configured. Please contact the administrator.")
        st.stop()

    if st.session_state.agent is None:
        st.session_state.agent = ArabicAgent(api_key=api_key, model=model)

    # Show user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        if any("\u0600" <= c <= "\u06FF" for c in prompt):
            st.markdown(f'<div class="rtl-text">{prompt}</div>',
                        unsafe_allow_html=True)
        else:
            st.markdown(prompt)

    # Get agent response
    with st.chat_message("assistant"):
        with st.spinner("🤔 Thinking..."):
            result = st.session_state.agent.chat(prompt)

        response_text = result["response"]
        tool_calls = result["tool_calls"]

        if any("\u0600" <= c <= "\u06FF" for c in response_text):
            st.markdown(f'<div class="rtl-text">{response_text}</div>',
                        unsafe_allow_html=True)
        else:
            st.markdown(response_text)

        if show_traces and tool_calls:
            with st.expander("🔧 Tool Calls", expanded=True):
                for tc in tool_calls:
                    result_preview = tc["result"][:200]
                    st.markdown(
                        f'<div class="tool-card">'
                        f'<div class="tool-name">🛠️ {tc["tool"]}</div>'
                        f'<div class="tool-args">📥 {tc["args"]}</div>'
                        f'<div class="tool-result">📤 {result_preview}</div>'
                        f'</div>',
                        unsafe_allow_html=True,
                    )

    st.session_state.messages.append({
        "role": "assistant",
        "content": response_text,
        "tool_calls": tool_calls,
    })
