# =========================
# 🎨 app.py (ADVANCED DASHBOARD UI)
# =========================

import streamlit as st
from agent import run_agent, modify_reply
import pandas as pd

st.set_page_config(page_title="AI Email Agent", layout="wide")

# =========================
# 🎨 CUSTOM STYLING
# =========================

st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}
.stApp {
    color: white;
}
textarea {
    border-radius: 10px !important;
}
button {
    border-radius: 10px !important;
}
</style>
""", unsafe_allow_html=True)

# =========================
# 🧠 HEADER
# =========================

st.title("🤖 Smart Email Auto-Reply Agent")
st.caption("Powered by Grok | Agentic AI with Memory & Decision Making")

# =========================
# 📊 LAYOUT
# =========================

col1, col2 = st.columns([2, 1])

# LEFT PANEL
with col1:
    st.subheader("📩 Input Email")
    email_input = st.text_area("Paste your email here:", height=200)

    if st.button("🚀 Generate Reply"):
        if email_input:
            with st.spinner("🧠 Agent Thinking..."):
                category, tone, reply = run_agent(email_input)

            st.session_state.reply = reply

            st.success("✅ Reply Generated")
            st.markdown(f"**📌 Category:** {category}")
            st.markdown(f"**🎯 Tone:** {tone}")

    if "reply" in st.session_state:
        st.subheader("✉️ AI Reply")
        st.write(st.session_state.reply)

        colA, colB, colC = st.columns(3)

        if colA.button("✏️ Shorten"):
            st.session_state.reply = modify_reply(st.session_state.reply, "Make it shorter")

        if colB.button("💼 More Professional"):
            st.session_state.reply = modify_reply(st.session_state.reply, "Make it more professional")

        if colC.button("😊 More Friendly"):
            st.session_state.reply = modify_reply(st.session_state.reply, "Make it more friendly")

        if st.button("✅ Approve Reply"):
            st.success("Reply Approved!")

# RIGHT PANEL
with col2:
    st.subheader("📊 Agent Memory")
    try:
        df = pd.read_csv("memory.csv")
        st.dataframe(df.tail(5))

        st.subheader("📈 Insights")
        st.bar_chart(df['category'].value_counts())
    except:
        st.write("No data yet")

# FOOTER
st.markdown("---")
st.caption("🚀 Built for Hackathons | Grok Powered Agent")
