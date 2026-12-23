import streamlit as st
from google import genai
from google.genai import types

API_KEY = st.secrets["API_KEY"]
MERA_NAAM = "Lalit Sahu"

client = genai.Client(api_key=API_KEY)

st.title("🤖 Lalit Sahu ka AI Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Mujhse kuch bhi poochiye..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        sawal = prompt.lower()
        if "kisne banaya" in sawal or "kaun banaya" in sawal or "who made you" in sawal:
            jawab = f"Mujhe **{MERA_NAAM}** ne banaya hai! Main unka personal AI assistant hoon."
        else:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=f"Tumhara naam Jarvis hai aur tumhe {MERA_NAAM} ne banaya hai. Hamesha Hinglish mein dostana andaaz mein baat karna."
                )
            )
            jawab = response.text

        st.markdown(jawab)
        st.session_state.messages.append({"role": "assistant", "content": jawab})
