import streamlit as st
from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO
from gtts import gTTS
import base64

API_KEY = st.secrets["API_KEY"]
MERA_NAAM = "Lalit Sahu"
MERA_STATE = "Odisha"

client = genai.Client(api_key=API_KEY)

st.set_page_config(
    page_title="Lalit Sahu AI",
    page_icon="✨",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Google / Gemini Clean Pure White UI CSS
st.markdown("""
<style>
    /* Pure White Clean Background */
    .stApp {
        background-color: #ffffff !important;
        color: #1f1f1f !important;
        font-family: 'Google Sans', 'Segoe UI', Roboto, sans-serif;
    }
    
    /* Hide Streamlit Menus & Footers */
    #MainMenu, footer, header, [data-testid="stToolbar"], [data-testid="stDecoration"], [data-testid="stStatusWidget"] {
        display: none !important;
        visibility: hidden !important;
    }

    /* Google-Style Clean Header */
    .google-header {
        text-align: center;
        padding: 10px 5px 12px 5px;
        border-bottom: 1px solid #f1f3f4;
        margin-bottom: 12px;
    }
    .google-title {
        font-size: 26px;
        font-weight: 700;
        background: linear-gradient(90deg, #4285f4, #9b72cb, #d96570);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
        letter-spacing: -0.3px;
    }
    .dev-pill {
        display: inline-block;
        margin-top: 6px;
        padding: 4px 14px;
        border-radius: 999px;
        font-size: 12px;
        font-weight: 600;
        color: #1a73e8;
        background-color: #e8f0fe;
        border: 1px solid #d2e3fc;
    }

    /* Clean Chat Bubbles */
    [data-testid="stChatMessage"] {
        background-color: #f8f9fa !important;
        border: 1px solid #e8eaed !important;
        border-radius: 18px !important;
        padding: 12px 16px !important;
        margin-bottom: 10px !important;
        color: #1f1f1f !important;
    }
    [data-testid="stChatMessage"] p, [data-testid="stChatMessage"] li, [data-testid="stChatMessage"] span {
        color: #1f1f1f !important;
        font-size: 15.5px !important;
        line-height: 1.55 !important;
    }

    /* Top Control Buttons & Radio Text */
    .stRadio label, .stCheckbox label, [data-testid="stWidgetLabel"] {
        color: #1f1f1f !important;
        font-weight: 500 !important;
    }
    .stButton > button {
        width: 100%;
        background-color: #f1f3f4 !important;
        color: #1f1f1f !important;
        border: 1px solid #dadce0 !important;
        border-radius: 999px !important;
        padding: 6px 12px !important;
        font-size: 13px !important;
        font-weight: 500 !important;
    }
    .stButton > button:hover {
        background-color: #e8eaed !important;
        border-color: #1a73e8 !important;
    }

    /* Google Pill-Shaped Bottom Input Bar */
    [data-testid="stChatInput"] {
        border-radius: 28px !important;
        border: 1px solid #dadce0 !important;
        background-color: #f0f4f9 !important;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.06) !important;
    }
    [data-testid="stChatInput"] textarea {
        color: #1f1f1f !important;
        caret-color: #1a73e8 !important;
        font-size: 16px !important;
    }
    [data-testid="stChatInput"] textarea::placeholder {
        color: #5f6368 !important;
        opacity: 1 !important;
    }
</style>
""", unsafe_allow_html=True)

def play_voice(text_to_speak):
    try:
        clean_text = text_to_speak.replace("*", "").replace("#", "").replace("✨", "").replace("🤖", "")
        tts = gTTS(text=clean_text, lang="hi", slow=False)
        audio_fp = BytesIO()
        tts.write_to_fp(audio_fp)
        audio_bytes = audio_fp.getvalue()
        
        st.audio(audio_bytes, format="audio/mp3", autoplay=True)
        b64 = base64.b64encode(audio_bytes).decode()
        st.markdown(f'<audio autoplay="true" style="display:none;"><source src="data:audio/mp3;base64,{b64}" type="audio/mp3"></audio>', unsafe_allow_html=True)
    except Exception:
        pass

# Google-Style Header + Developer Badge
st.markdown(f"""
<div class="google-header">
    <h1 class="google-title">✨ {MERA_NAAM} AI</h1>
    <div class="dev-pill">Developed by {MERA_NAAM} • {MERA_STATE}</div>
</div>
""", unsafe_allow_html=True)

if "show_camera" not in st.session_state:
    st.session_state.show_camera = False
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clean Top Control Bar
c1, c2, c3, c4 = st.columns([2.2, 1.0, 1.0, 0.7])
with c1:
    mode = st.radio("Mode", ["💬 Chat", "🎨 Photo Edit"], horizontal=True, label_visibility="collapsed")
with c2:
    if st.button("📸 Cam"):
        st.session_state.show_camera = not st.session_state.show_camera
with c3:
    voice_on = st.toggle("🔊 Voice", value=True)
with c4:
    if st.button("🗑️"):
        st.session_state.messages = []
        st.session_state.show_camera = False
        st.rerun()

camera_photo = None
if st.session_state.show_camera:
    camera_photo = st.camera_input("📸 Photo khinchein")

# Clean Chat History
for msg in st.session_state.messages:
    avatar = "🧑" if msg["role"] == "user" else "✨"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])

# Google-Style Bottom Input Bar (+ Photo, Mic, Clear Black Text)
user_input = st.chat_input(
    "Ask Lalit Sahu AI...",
    accept_file=True,
    file_type=["jpg", "jpeg", "png"],
    accept_audio=True,
)

if user_input:
    prompt_text = user_input.text or ""
    uploaded_files = user_input.files or []
    audio_file = user_input.audio

    with st.chat_message("user", avatar="🧑"):
        image = None
        if uploaded_files:
            image = Image.open(uploaded_files[0])
            st.image(image, width=250)
        elif camera_photo is not None:
            image = Image.open(camera_photo)
            st.image(image, width=250)

        if audio_file:
            st.audio(audio_file)
            if not prompt_text:
                prompt_text = "🎙️ [Voice Message]"
        if prompt_text:
            st.markdown(prompt_text)

    st.session_state.messages.append({"role": "user", "content": prompt_text})

    with st.chat_message("assistant", avatar="✨"):
        sawal = prompt_text.lower()
        jawab = ""
        if not audio_file and ("kisne banaya" in sawal or "kaun banaya" in sawal or "who made you" in sawal):
            jawab = f"Mujhe **{MERA_NAAM}** ({MERA_STATE}) ne develop kiya hai! Main unka personal AI assistant hoon."
            st.markdown(jawab)
            st.session_state.messages.append({"role": "assistant", "content": jawab})

        elif mode == "🎨 Photo Edit" and not audio_file:
            with st.spinner("✨ Photo ban rahi hai..."):
                try:
                    contents = [image, prompt_text] if image is not None else prompt_text
                    response = client.models.generate_content(
                        model="gemini-2.5-flash-image",
                        contents=contents,
                        config=types.GenerateContentConfig(
                            response_modalities=["TEXT", "IMAGE"]
                        )
                    )
                    jawab = "Aapki photo taiyar hai!"
                    for part in response.candidates[0].content.parts:
                        if part.text:
                            st.markdown(part.text)
                            jawab = part.text
                        if part.inline_data:
                            edited_img = Image.open(BytesIO(part.inline_data.data))
                            st.image(edited_img)
                            buf = BytesIO()
                            edited_img.save(buf, format="PNG")
                            st.download_button("⬇️ Download Photo", data=buf.getvalue(), file_name="lalit_ai.png", mime="image/png")
                    st.session_state.messages.append({"role": "assistant", "content": jawab})
                except Exception as e:
                    jawab = "Photo edit karne mein error aaya."
                    st.error(f"Error: {e}")

        else:
            with st.spinner("Soch raha hoon..."):
                contents = []
                if image is not None:
                    contents.append(image)
                if audio_file is not None:
                    contents.append(types.Part.from_bytes(data=audio_file.getvalue(), mime_type="audio/wav"))
                    contents.append(f"User ne yeh voice message bheja hai. Ise dhyan se suno aur Hinglish mein jawab do. Agar pooche kisne banaya, toh sirf {MERA_NAAM} ({MERA_STATE}) ka naam lena.")
                elif prompt_text:
                    contents.append(prompt_text)

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=contents,
                    config=types.GenerateContentConfig(
                        system_instruction=f"Tumhara naam Jarvis hai aur tumhe {MERA_NAAM} ({MERA_STATE}) ne develop kiya hai. Agar koi pooche kisne banaya, toh sirf {MERA_NAAM} ({MERA_STATE}) ka naam lena. Hamesha Hinglish mein dostana, smart aur chhota saaf jawab dena."
                    )
                )
                jawab = response.text
                st.markdown(jawab)
                st.session_state.messages.append({"role": "assistant", "content": jawab})

        if voice_on and jawab:
            play_voice(jawab)
