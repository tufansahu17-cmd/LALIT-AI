import streamlit as st
import streamlit.components.v1 as components
from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO
from gtts import gTTS
import requests
import urllib.parse
import json
import random

API_KEY = st.secrets["API_KEY"]
MERA_NAAM = "Lalit Sahu"
MERA_STATE = "Odisha"
SECRET_CODE = "lalit777"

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
    .stApp {
        background-color: #ffffff !important;
        color: #1f1f1f !important;
        font-family: 'Google Sans', 'Segoe UI', Roboto, sans-serif;
    }
    #MainMenu, footer, header, [data-testid="stToolbar"], [data-testid="stDecoration"], [data-testid="stStatusWidget"] {
        display: none !important;
        visibility: hidden !important;
    }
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
    }
    .stCheckbox label, [data-testid="stWidgetLabel"] {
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
    [data-testid="stChatInput"] {
        border-radius: 28px !important;
        border: 1px solid #dadce0 !important;
        background-color: #f0f4f9 !important;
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

def speak_direct(text_to_speak):
    clean_text = text_to_speak.replace("*", "").replace("#", "").replace("✨", "").replace("🤖", "").replace("👑", "").replace("\n", " ")
    safe_js_text = json.dumps(clean_text)
    
    components.html(f"""
        <div style="margin-top:4px;">
            <button onclick="playNow()" style="background:#e8f0fe; color:#1a73e8; border:1px solid #d2e3fc; border-radius:20px; padding:6px 14px; font-size:13px; font-weight:600; cursor:pointer;">
                🔊 Awaaz Suno (Tap Karein)
            </button>
        </div>
        <script>
            function playNow() {{
                window.speechSynthesis.cancel();
                var msg = new SpeechSynthesisUtterance({safe_js_text});
                msg.lang = 'hi-IN';
                msg.rate = 1.0;
                window.speechSynthesis.speak(msg);
            }}
            playNow();
        </script>
    """, height=42)

    try:
        tts = gTTS(text=clean_text, lang="hi", slow=False)
        audio_fp = BytesIO()
        tts.write_to_fp(audio_fp)
        st.audio(audio_fp.getvalue(), format="audio/mp3")
    except Exception:
        pass

def generate_free_image(prompt_en):
    encoded = urllib.parse.quote(prompt_en[:200])
    seed = random.randint(1, 99999)
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    
    # Try Endpoint 1 (Pollinations Flux)
    urls = [
        f"https://pollinations.ai{encoded}?width=1024&height=1024&seed={seed}&nologo=true&model=flux",
        f"https://pollinations.ai{encoded}?width=1024&height=1024&seed={seed}&nologo=true"
    ]
    
    # Agar user ne HF_TOKEN Secrets mein daala ho toh FLUX.1-schnell chalayega
    if "HF_TOKEN" in st.secrets:
        try:
            hf_url = "https://huggingface.co"
            hf_headers = {"Authorization": f"Bearer {st.secrets['HF_TOKEN']}"}
            r = requests.post(hf_url, headers=hf_headers, json={"inputs": prompt_en}, timeout=45)
            if r.status_code == 200 and len(r.content) > 2000:
                return r.content
        except Exception:
            pass

    for u in urls:
        try:
            r = requests.get(u, headers=headers, timeout=45)
            if r.status_code == 200 and "image" in r.headers.get("Content-Type", "") and len(r.content) > 2000:
                return r.content
        except Exception:
            continue
    return None

# Header + Branding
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
if "last_image" not in st.session_state:
    st.session_state.last_image = None
if "is_boss" not in st.session_state:
    st.session_state.is_boss = False

# Top Clean Control Bar
c1, c2, c3 = st.columns([1.2, 1.2, 0.8])
with c1:
    if st.button("📸 Camera"):
        st.session_state.show_camera = not st.session_state.show_camera
with c2:
    voice_on = st.toggle("🔊 Awaaz", value=True)
with c3:
    if st.button("🗑️ Clear"):
        st.session_state.messages = []
        st.session_state.last_image = None
        st.session_state.show_camera = False
        st.session_state.is_boss = False
        st.rerun()

camera_photo = None
if st.session_state.show_camera:
    camera_photo = st.camera_input("📸 Photo khinchein")

# Chat History
for msg in st.session_state.messages:
    avatar = "👑" if (msg["role"] == "user" and st.session_state.is_boss) else ("🧑" if msg["role"] == "user" else "✨")
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])

# Bottom Gemini-Style Bar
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

    with st.chat_message("user", avatar="👑" if st.session_state.is_boss else "🧑"):
        image = None
        if uploaded_files:
            image = Image.open(uploaded_files[0])
            st.session_state.last_image = image
            st.image(image, width=250)
        elif camera_photo is not None:
            image = Image.open(camera_photo)
            st.session_state.last_image = image
            st.image(image, width=250)

        if audio_file:
            st.audio(audio_file)
            if not prompt_text:
                prompt_text = "🎙️ [Voice Message]"
        if prompt_text:
            st.markdown(prompt_text)

    st.session_state.messages.append({"role": "user", "content": prompt_text})

    with st.chat_message("assistant", avatar="✨"):
        actual_request = prompt_text
        if audio_file is not None:
            with st.spinner("🎙️ Aapki awaaz sun raha hoon..."):
                transcribe_res = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=[
                        types.Part.from_bytes(data=audio_file.getvalue(), mime_type="audio/wav"),
                        "Transcribe exactly what the user said in this audio (in Hindi/Hinglish text only, nothing else)."
                    ]
                )
                actual_request = transcribe_res.text.strip()
                st.caption(f"🗣️ Aapne kaha: *{actual_request}*")

        sawal = actual_request.lower()
        jawab = ""

        boss_claims = ["malik", "maalik", "owner", "boss", "maine banaya", "main lalit"]
        claims_to_be_boss = any(w in sawal for w in boss_claims)

        refers_old_photo = any(w in sawal for w in ["is photo", "us photo", "jo photo", "pichhli photo", "bheja tha", "bheji thi", "wali photo", "same photo"])
        active_image = image if image is not None else (st.session_state.last_image if refers_old_photo else None)

        photo_keywords = ["photo bana", "image bana", "picture bana", "photo edit", "edit kar", "4k", "16k", "hdr", "dslr", "background", "realistic bana", "generate image"]
        wants_photo = any(word in sawal for word in photo_keywords)

        # 1. Secret Code Check
        if SECRET_CODE in sawal.replace(" ", ""):
            st.session_state.is_boss = True
            jawab = f"👑 Pranam Boss **{MERA_NAAM}**! Aapka secret code verify ho gaya hai. Bataiye Boss, aaj main aapke liye kya kar sakta hoon?"
            st.markdown(jawab)
            st.session_state.messages.append({"role": "assistant", "content": jawab})

        # 2. Malik Claim Check
        elif claims_to_be_boss and not st.session_state.is_boss:
            jawab = f"Mere asli maalik sirf **{MERA_NAAM}** ({MERA_STATE}) hain! Agar aap hi mere maalik hain, toh apna **secret code** bataiye, warna main maanunga nahi! 😎"
            st.markdown(jawab)
            st.session_state.messages.append({"role": "assistant", "content": jawab})

        # 3. Developer Question
        elif "kisne banaya" in sawal or "kaun banaya" in sawal or "who made you" in sawal or "developer" in sawal:
            jawab = f"Mujhe **{MERA_NAAM}** ({MERA_STATE}) ne develop kiya hai! Wahi mere asli maalik aur creator hain."
            st.markdown(jawab)
            st.session_state.messages.append({"role": "assistant", "content": jawab})

        # 4. Photo Studio (Multi-Engine)
        elif wants_photo:
            with st.spinner("✨ 4K HD Photo taiyar ho rahi hai..."):
                if active_image is not None:
                    desc_res = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=[active_image, f"Describe the person's clothing, pose, face expression, and style in English, and apply this edit: {actual_request}. Ultra-realistic 4K DSLR HDR photography. Output ONLY a short 25-word English prompt."]
                    )
                    final_prompt = desc_res.text.strip()
                else:
                    trans_res = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=f"Convert this request into an ultra-realistic 4K DSLR photography prompt in English (ONLY 25-word English prompt): {actual_request}"
                    )
                    final_prompt = trans_res.text.strip()

                img_bytes = generate_free_image(final_prompt)
                if img_bytes:
                    generated_img = Image.open(BytesIO(img_bytes))
                    st.image(generated_img, caption="✨ Lalit Sahu AI 4K Studio")
                    st.download_button("⬇️ HD Photo Download Karein", data=img_bytes, file_name="lalit_sahu_ai_4k.png", mime="image/png")
                    jawab = "Boss, aapki 4K realistic photo taiyar hai!" if st.session_state.is_boss else "Aapki 4K realistic photo taiyar hai!"
                else:
                    jawab = "Abhi free photo servers par traffic zyada hai. Permanent 100% fast photo generation ke liye Streamlit Secrets mein free HuggingFace HF_TOKEN add karein."
                    st.warning(jawab)

                st.session_state.messages.append({"role": "assistant", "content": jawab})

        # 5. Normal Chat
        else:
            with st.spinner("Soch raha hoon..."):
                contents = []
                if active_image is not None:
                    contents.append(active_image)
                contents.append(actual_request)

                boss_instruction = f"User tumhara asli maalik aur creator {MERA_NAAM} ({MERA_STATE}) hai, isliye use izzat se 'Boss' ya 'Lalit Sir' keh kar baat karna." if st.session_state.is_boss else f"User ek aam visitor hai. Tumhe {MERA_NAAM} ({MERA_STATE}) ne develop kiya hai."

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=contents,
                    config=types.GenerateContentConfig(
                        system_instruction=f"Tumhara naam Jarvis hai. {boss_instruction} Hamesha Hinglish mein dostana, smart aur chhota saaf jawab dena."
                    )
                )
                jawab = response.text
                st.markdown(jawab)
                st.session_state.messages.append({"role": "assistant", "content": jawab})

        if voice_on and jawab:
            speak_direct(jawab)
