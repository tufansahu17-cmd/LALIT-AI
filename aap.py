import streamlit as st
from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO
from gtts import gTTS

API_KEY = st.secrets["API_KEY"]
MERA_NAAM = "Lalit Sahu"

client = genai.Client(api_key=API_KEY)

st.title("🤖 Lalit Sahu ka AI Assistant")

# 1. Photo upload karne ka option
uploaded_file = st.file_uploader("📷 Photo upload karein (Edit ya sawal ke liye)", type=["jpg", "jpeg", "png"])
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Aapki Photo", width=250)

# 2. Mode aur Voice setting
col1, col2 = st.columns([2, 1])
with col1:
    mode = st.radio("Kya karna hai?", ["💬 Chat / Sawal-Jawab", "🎨 Photo Edit / Banayein"], horizontal=True)
with col2:
    voice_on = st.checkbox("🔊 Awaaz mein jawab", value=True)

# 3. Mic se bol kar sawal poochhne ka button
audio_value = st.audio_input("🎙️ Mic dabakar bol kar poochein")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

text_prompt = st.chat_input("Yahan likhein ya upar Mic se bolein...")

prompt = None
is_voice = False

if text_prompt:
    prompt = text_prompt
elif audio_value is not None:
    if "last_audio" not in st.session_state or st.session_state.last_audio != audio_value.getvalue():
        st.session_state.last_audio = audio_value.getvalue()
        is_voice = True
        prompt = "🎙️ [Voice Message Bheja]"

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        sawal = prompt.lower()
        if not is_voice and ("kisne banaya" in sawal or "kaun banaya" in sawal or "who made you" in sawal):
            jawab = f"Mujhe {MERA_NAAM} ne banaya hai! Main unka personal AI assistant hoon."
            st.markdown(jawab)
            st.session_state.messages.append({"role": "assistant", "content": jawab})

        elif mode == "🎨 Photo Edit / Banayein" and not is_voice:
            try:
                contents = [image, prompt] if uploaded_file is not None else prompt
                response = client.models.generate_content(
                    model="gemini-2.5-flash-image",
                    contents=contents,
                    config=types.GenerateContentConfig(
                        response_modalities=["TEXT", "IMAGE"]
                    )
                )
                jawab = "✅ Photo taiyar hai!"
                for part in response.candidates[0].content.parts:
                    if part.text:
                        st.markdown(part.text)
                        jawab = part.text
                    if part.inline_data:
                        edited_img = Image.open(BytesIO(part.inline_data.data))
                        st.image(edited_img, caption="✨ AI dwara banayi gayi photo")
                        buf = BytesIO()
                        edited_img.save(buf, format="PNG")
                        st.download_button("⬇️ Photo Download Karein", data=buf.getvalue(), file_name="lalit_ai_edit.png", mime="image/png")
                st.session_state.messages.append({"role": "assistant", "content": jawab})
            except Exception as e:
                jawab = "Photo edit karne mein error aaya."
                st.error(f"Error: {e}")

        else:
            contents = []
            if uploaded_file is not None:
                contents.append(image)
            if is_voice:
                contents.append(types.Part.from_bytes(data=audio_value.getvalue(), mime_type="audio/wav"))
                contents.append("User ne yeh voice message bheja hai. Ise dhyan se suno aur Hinglish mein jawab do. Agar user pooche ki tumhe kisne banaya hai, toh sirf Lalit Sahu ka naam lena.")
            else:
                contents.append(prompt)

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=contents,
                config=types.GenerateContentConfig(
                    system_instruction=f"Tumhara naam Jarvis hai aur tumhe {MERA_NAAM} ne banaya hai. Agar koi pooche kisne banaya, toh sirf {MERA_NAAM} ka naam lena. Hamesha Hinglish mein dostana andaaz mein chhota aur saaf jawab dena."
                )
            )
            jawab = response.text
            st.markdown(jawab)
            st.session_state.messages.append({"role": "assistant", "content": jawab})

        if voice_on and jawab:
            try:
                clean_text = jawab.replace("*", "").replace("#", "")
                tts = gTTS(text=clean_text, lang="hi", slow=False)
                audio_fp = BytesIO()
                tts.write_to_fp(audio_fp)
                st.audio(audio_fp.getvalue(), format="audio/mp3", autoplay=True)
            except Exception:
                pass


