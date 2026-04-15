# =========================
# 📧 AGENT.PY (GROQ VERSION - WORKING)
# =========================

import os
import pandas as pd
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MEMORY_FILE = "memory.csv"

# Initialize memory
if not os.path.exists(MEMORY_FILE):
    df = pd.DataFrame(columns=["email", "category", "tone"])
    df.to_csv(MEMORY_FILE, index=False)


# =========================
# 🧠 CORE FUNCTION
# =========================
def generate(prompt):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",   # ✅ latest working model
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content.strip()


# =========================
# AGENT FUNCTIONS
# =========================

def classify_email(email):
    return generate(f"""
    Classify this email into ONE category:
    Formal, Casual, Urgent, Complaint

    Email:
    {email}

    Only return the category.
    """)


def decide_tone(category):
    mapping = {
        "Formal": "Professional and polite",
        "Casual": "Friendly and relaxed",
        "Urgent": "Short and immediate",
        "Complaint": "Apologetic and helpful"
    }
    return mapping.get(category.strip(), "Professional")


def generate_reply(email, tone):
    return generate(f"""
    Write a reply email with this tone: {tone}.
    Keep it concise and human-like.

    Email:
    {email}
    """)


def modify_reply(reply, instruction):
    return generate(f"""
    Modify this email reply.

    Instruction: {instruction}

    Reply:
    {reply}
    """)


def save_memory(email, category, tone):
    try:
        df = pd.read_csv(MEMORY_FILE)
    except:
        df = pd.DataFrame(columns=["email", "category", "tone"])

    df.loc[len(df)] = [email, category, tone]
    df.to_csv(MEMORY_FILE, index=False)


def run_agent(email):
    category = classify_email(email)
    tone = decide_tone(category)
    reply = generate_reply(email, tone)

    save_memory(email, category, tone)

    return category, tone, reply