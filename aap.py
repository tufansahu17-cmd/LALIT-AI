import streamlit as st
from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO
from gtts import gTTS
import base64

API_KEY = st.secrets["API_KEY"]
MERA_NAAM = "Lalit Sahu"

client = genai.Client(api_key=API_KEY)

st.set_page_config(
    page_title="Lalit Sahu AI",
    page_icon="💖",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom VIP Glowing Pink & Rose-Gold CSS Design
st.markdown("""
<style>
    .stApp {
        background: radial-gradient(circle at top, #2d0c24 0%, #160713 55%, #0a0309 100%);
        color: #fdf2f8;
    }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    .vip-header {
        text-align: center;
        padding: 14px 10px 8px 10px;
        margin-bottom: 8px;
    }
    .glow-logo {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 66px;
        height: 66px;
        border-radius: 50%;
        background: linear-gradient(135deg, #ff758c 0%, #ff0844 50%, #d946ef 100%);
        box-shadow: 0 0 25px rgba(255, 20, 147, 0.8), 0 0 55px rgba(217, 70, 239, 0.5);
        font-size: 32px;
        margin-bottom: 8px;
        animation: pulsePink 2.8s infinite alternate;
    }
    @keyframes pulsePink {
        0% { box-shadow: 0 0 18px rgba(255, 20, 147, 0.65), 0 0 35px rgba(236, 72, 153, 0.35); transform: scale(1); }
        100% { box-shadow: 0 0 34px rgba(255, 105, 180, 0.95), 0 0 65px rgba(217, 70, 239, 0.7); transform: scale(1.05); }
    }
    .vip-title {
        font-size: 28px;
        font-weight: 800;
        background: linear-gradient(90deg, #ff9a9e, #ff4d94, #f472b6, #e879f9);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }
    .vip-subtitle {
        font-size: 13px;
        color: #f9a8d4;
        margin-top: 3px;
    }
    .welcome-card {
        background: rgba(56, 16, 44, 0.55);
        border: 1px solid rgba(244, 114, 182, 0.35);
        border-radius: 18px;
        padding: 18px;
        text-align: center;
        backdrop-filter: blur(12px);
        box-shadow: 0 8px 32px rgba(236, 72, 153, 0.2);
        margin: 12px 0 18px 0;
    }
    [data-testid="stChatMessage"] {
        background: rgba(52, 15, 41, 0.55);
        border: 1px solid rgba(244, 114, 182, 0.22);
        border-radius: 16px;
        padding: 12px 16px;
        margin-bottom: 10px;
        backdrop-filter: blur(8px);
    }
    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, rgba(80, 20, 62, 0.85), rgba(50, 12, 38, 0.95)) !important;
        color: #fce7f3 !important;
        border: 1px solid rgba(244, 114, 182, 0.45) !important;
        border-radius: 12px !important;
        padding: 8px 10px !important;
        font-size: 13px !important;
        transition: all 0.25s ease !important;
    }
    .stButton > button:hover {
        border-color: #ff4d94 !important;
        box-shadow: 0 0 18px rgba(255, 77, 148, 0.55) !important;
    }
    [data-testid="stChatInput"] {
        border-radius: 24px !important;
        border: 1.5px solid rgba(244, 114, 182, 0.55) !important;
        box-shadow: 0 0 22px rgba(236, 72, 153, 0.28) !important;
        background: rgba(32, 9, 25, 0.92) !important;
    }
</style>
""", unsafe_allow_html=True)

# Voice bajane ka special function (Autoplay + Visible Player)
def play_voice(text_to_speak):
    try:
        clean_text = text_to_speak.replace("*", "").replace("#", "").replace("💖", "").replace("✨", "").replace("🤖", "")
        tts = gTTS(text=clean_text, lang="hi", slow=False)
        audio_fp = BytesIO()
        tts.write_to_fp(audio_fp)
        audio_bytes = audio_fp.getvalue()
        
        # Visible Streamlit Audio Player
        st.audio(audio_bytes, format="audio/mp3", autoplay=True)
        
        # Extra HTML Auto-Play Trigger (Mobile/PC browsers ke liye)
        b64 = base64.b64encode(audio_bytes).decode()
        audio_html = f"""
            <audio autoplay="true" style="display:none;">
                <source src="data:audio/mp3;base64,{b64}" type="audio/mp3">
            </audio>
        """
        st.markdown(audio_html, unsafe_allow_html=True)
    except Exception as e:
        st.warning(f"Awaaz chalane mein dikkat aayi: {e}")

# Top Glowing Pink Logo & Branding
st.markdown(f"""
<div class="vip-header">
    <div class="glow-logo">💖</div>
    <h1 class="vip-title">{MERA_NAAM} AI</h1>
    <p class="vip-subtitle">✨ Personal AI • Camera • Gallery • Voice • Pink Edition</p>
</div>
""", unsafe_allow_html=True)

if "show_camera" not in st.session_state:
    st.session_state.show_camera = False
if "messages" not in st.session_state:
    st.session_state.messages = []

# Top Control Bar
c1, c2, c3, c4 = st.columns([2.0, 1.0, 1.0, 0.8])
with c1:
    mode = st.radio("Mode", ["💬 Smart Chat", "🎨 Photo Studio"], horizontal=True, label_visibility="collapsed")
with c2:
    if st.button("📸 Camera"):
        st.session_state.show_camera = not st.session_state.show_camera
with c3:
    voice_on = st.toggle("🔊 Awaaz", value=True)
with c4:
    if st.button("🗑️"):
        st.session_state.messages = []
        st.session_state.show_camera = False
        st.rerun()

# Live Camera Box
camera_photo = None
if st.session_state.show_camera:
    camera_photo = st.camera_input("📸 Camera se seedha photo khinchein")

# Home Screen Welcome Card & Quick Prompts
quick_prompt = None
if len(st.session_state.messages) == 0:
    st.markdown(f"""
    <div class="welcome-card">
        <h3 style="margin:0 0 6px 0; color:#fdf2f8;">Namaste! Main {MERA_NAAM} ka AI hoon 💖</h3>
        <p style="margin:0; font-size:14px; color:#fbcfe8;">Upar <b>📸 Camera</b> se photo khinchein, neeche <b>+</b> se Gallery se bhejein, ya <b>Mic 🎙️</b> se bolein!</p>
    </div>
    """, unsafe_allow_html=True)

    q1, q2 = st.columns(2)
    with q1:
        if st.button("🤖 Tujhe kisne banaya hai?"):
            quick_prompt = "Tujhe kisne banaya hai?"
        if st.button("🎨 Ek royal lion ki photo banao"):
            quick_prompt = "Ek royal glowing lion ki realistic photo banao"
            mode = "🎨 Photo Studio"
    with q2:
        if st.button("🔥 Ek zabardast attitude shayari sunao"):
            quick_prompt = "Ek zabardast attitude shayari Hinglish mein sunao"
        if st.button("💡 Aaj kuch naya aur interesting batao"):
            quick_prompt = "Aaj mujhe kuch naya aur mind-blowing fact batao Hinglish mein"

# Purani Chat History Dikhana
for msg in st.session_state.messages:
    avatar = "🧑‍💻" if msg["role"] == "user" else "💖"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])

# Bottom Gemini-Style Input Bar
user_input = st.chat_input(
    "Kuch bhi poochein, + se photo bhejein ya Mic se bolein...",
    accept_file=True,
    file_type=["jpg", "jpeg", "png"],
    accept_audio=True,
)

prompt_text = ""
uploaded_files = []
audio_file = None

if quick_prompt:
    prompt_text = quick_prompt
elif user_input:
    prompt_text = user_input.text or ""
    uploaded_files = user_input.files or []
    audio_file = user_input.audio

if prompt_text or uploaded_files or audio_file:
    with st.chat_message("user", avatar="🧑‍💻"):
        image = None
        if uploaded_files:
            image = Image.open(uploaded_files[0])
            st.image(image, caption="🖼️ Gallery Photo", width=260)
        elif camera_photo is not None:
            image = Image.open(camera_photo)
            st.image(image, caption="📸 Camera Photo", width=260)

        if audio_file:
            st.audio(audio_file)
            if not prompt_text:
                prompt_text = "🎙️ [Voice Message]"
        if prompt_text:
            st.markdown(prompt_text)

    st.session_state.messages.append({"role": "user", "content": prompt_text})

    with st.chat_message("assistant", avatar="💖"):
        sawal = prompt_text.lower()
        jawab = ""
        if not audio_file and ("kisne banaya" in sawal or "kaun banaya" in sawal or "who made you" in sawal):
            jawab = f"Mujhe **{MERA_NAAM}** ne banaya hai! Main unka personal next-gen AI assistant hoon. 💖"
            st.markdown(jawab)
            st.session_state.messages.append({"role": "assistant", "content": jawab})

        elif mode == "🎨 Photo Studio" and not audio_file:
            with st.spinner("✨ AI aapki photo taiyar kar raha hai..."):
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
                            st.image(edited_img, caption="✨ Lalit Sahu AI Studio")
                            buf = BytesIO()
                            edited_img.save(buf, format="PNG")
                            st.download_button("⬇️ HD Photo Download Karein", data=buf.getvalue(), file_name="lalit_ai_studio.png", mime="image/png")
                    st.session_state.messages.append({"role": "assistant", "content": jawab})
                except Exception as e:
                    jawab = "Photo studio mein abhi error aaya hai."
                    st.error(f"Error: {e}")

        else:
            with st.spinner("💖 Soch raha hoon..."):
                contents = []
                if image is not None:
                    contents.append(image)
                if audio_file is not None:
                    contents.append(types.Part.from_bytes(data=audio_file.getvalue(), mime_type="audio/wav"))
                    contents.append("User ne yeh voice message bheja hai. Ise dhyan se suno aur Hinglish mein jawab do. Agar user pooche ki tumhe kisne banaya hai, toh sirf Lalit Sahu ka naam lena.")
                elif prompt_text:
                    contents.append(prompt_text)

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=contents,
                    config=types.GenerateContentConfig(
                        system_instruction=f"Tumhara naam Jarvis hai aur tumhe {MERA_NAAM} ne banaya hai. Agar koi pooche kisne banaya, toh sirf {MERA_NAAM} ka naam lena. Hamesha Hinglish mein dostana, smart aur chhota saaf jawab dena."
                    )
                )
                jawab = response.text
                st.markdown(jawab)
                st.session_state.messages.append({"role": "assistant", "content": jawab})

        if voice_on and jawab:
            play_voice(jawab)
