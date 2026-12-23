import os, requests, streamlit as st
from notify import send_visit_alert

MODEL = "gemini-3.5-flash-lite"
st.set_page_config(page_title="AI YouTube Script Studio", page_icon="✨", layout="wide")
if "notified" not in st.session_state:
    send_visit_alert("AI YouTube Script Studio")
    st.session_state["notified"] = True

st.markdown("<div style='background:linear-gradient(135deg,#991B1B,#312E81,#0F172A);border-radius:16px;padding:24px 30px;margin-bottom:18px;'><h1 style='margin:0;color:#F8FAFC;'>AI YouTube Script Studio</h1><p style='margin:6px 0 0;color:#CBD5E1;'>Hooks, Full Scripts, Titles & Descriptions</p></div>", unsafe_allow_html=True)

with st.sidebar:
    st.header("Settings")
    key = st.text_input("Gemini API Key", value=os.getenv("GEMINI_API_KEY", ""), type="password")

txt = st.text_area("Enter your input:", height=160, placeholder="e.g. How to build your first AI internship agent with Python")
if st.button("Generate", type="primary"):
    if not key: st.warning("Sidebar me Gemini API Key dalo!")
    elif not txt.strip(): st.warning("Pehle input likho!")
    else:
        with st.spinner("Generating..."):
            r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={key}",
                json={"contents": [{"parts": [{"text": "Write 5 clickable YouTube titles, a 15-second hook, structured script outline, and SEO description for:\n\n" + txt}]}]}, timeout=40)
            r.raise_for_status()
            st.markdown(r.json()["candidates"][0]["content"]["parts"][0]["text"])
