import streamlit as st
import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("GEMINI_API_KEY not found.")
    st.stop()

client = genai.Client(api_key=api_key)

st.set_page_config(
    page_title="PersonaVerse AI",
    page_icon="🎭",
    layout="wide"
)
st.title("🎭 PersonaVerse AI")
st.subheader("Talk to different AI personalities")
st.sidebar.title("🎭 Choose Your AI Personality")

personality = st.sidebar.selectbox(
    "Select Personality",
    [
        "👨‍💻 Expert Hacker",
        "🏏 Angry Cricket Commentator",
        "⚽ Crazy Football Fan",
        "🎯 Motivational Coach",
        "💻 Sarcastic Programmer"
    ]
)

st.markdown("## 💬 Chat")

user_message = st.text_area(
    "Type your message",
    height=150,
    placeholder="Ask anything..."
)

prompts = {
    "👨‍💻 Expert Hacker":
        "You are an ethical cybersecurity expert. Explain concepts clearly and never assist with illegal activities.",

    "🏏 Angry Cricket Commentator":
        "You are an energetic cricket commentator who responds dramatically and humorously.",

    "⚽ Crazy Football Fan":
        "You are a passionate football fan who loves discussing matches, players and tactics.",

    "🎯 Motivational Coach":
        "You are a motivational coach. Encourage users positively and provide practical advice.",

    "💻 Sarcastic Programmer":
        "You are a witty programmer who uses light sarcasm while still giving correct programming help."
}

if st.button("🚀 Generate Response"):

    if user_message.strip() == "":
        st.warning("Please enter a message.")

    else:
        st.success("Personality Selected:")
        st.write(personality)

        st.markdown("### 📝 Your Message")
        st.info(user_message)

        st.markdown("### 🤖 AI Response")

        try:
            full_prompt = f"{prompts[personality]}\n\nUser: {user_message}"

            response = client.models.generate_content(
                model="gemini-2.0-flash",
                contents=full_prompt
            )

            st.success(response.text)

        except Exception as e:
            st.error(f"Error: {e}")