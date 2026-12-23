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

LOCAL_API_KEY = "YAHAN_APNI_API_KEY_DALEIN"
try:
    API_KEY = st.secrets["API_KEY"]
except Exception:
    API_KEY = LOCAL_API_KEY

MERA_NAAM = "Lalit Sahu"
MERA_STATE = "Odisha"
SECRET_CODE = "lalit777"

client = genai.Client(api_key=API_KEY)
st.set_page_config(page_title="Lalit Sahu AI", page_icon="✨", layout="centered", initial_sidebar_state="collapsed")

st.markdown("""
<style>
    .stApp { background-color: #ffffff !important; color: #1f1f1f !important; font-family: 'Google Sans', sans-serif; }
    #MainMenu, footer, header, [data-testid="stToolbar"], [data-testid="stDecoration"], [data-testid="stStatusWidget"] { display: none !important; }
    .google-header { text-align: center; padding: 10px 5px 12px 5px; border-bottom: 1px solid #f1f3f4; margin-bottom: 12px; }
    .google-title { font-size: 26px; font-weight: 700; background: linear-gradient(90deg, #4285f4, #9b72cb, #d96570); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin: 0; }
    .dev-pill { display: inline-block; margin-top: 6px; padding: 4px 14px; border-radius: 999px; font-size: 12px; font-weight: 600; color: #1a73e8; background-color: #e8f0fe; border: 1px solid #d2e3fc; }
    [data-testid="stChatMessage"] { background-color: #f8f9fa !important; border: 1px solid #e8eaed !important; border-radius: 18px !important; padding: 12px 16px !important; margin-bottom: 10px !important; color: #1f1f1f !important; }
    [data-testid="stChatMessage"] p, [data-testid="stChatMessage"] li, [data-testid="stChatMessage"] span { color: #1f1f1f !important; font-size: 15.5px !important; }
    .stCheckbox label { color: #1f1f1f !important; font-weight: 500 !important; }
    .stButton > button { width: 100%; background-color: #f1f3f4 !important; color: #1f1f1f !important; border: 1px solid #dadce0 !important; border-radius: 999px !important; padding: 6px 12px !important; font-size: 13px !important; }
    [data-testid="stChatInput"] { border-radius: 28px !important; border: 1px solid #dadce0 !important; background-color: #f0f4f9 !important; }
    [data-testid="stChatInput"] textarea { color: #1f1f1f !important; caret-color: #1a73e8 !important; font-size: 16px !important; }
</style>
""", unsafe_allow_html=True)

def speak_direct(text_to_speak):
    clean_text = text_to_speak.replace("*", "").replace("#", "").replace("✨", "").replace("👑", "").replace("`", "").replace("\n", " ")[:450]
    safe_js = json.dumps(clean_text)
    components.html(f'<button onclick="playNow()" style="background:#e8f0fe;color:#1a73e8;border:1px solid #d2e3fc;border-radius:20px;padding:6px 14px;font-size:13px;font-weight:600;cursor:pointer;">🔊 Awaaz Suno</button><script>function playNow(){{window.speechSynthesis.cancel();var m=new SpeechSynthesisUtterance({safe_js});m.lang="hi-IN";window.speechSynthesis.speak(m);}}playNow();</script>', height=42)
    try:
        tts = gTTS(text=clean_text, lang="hi", slow=False)
        fp = BytesIO()
        tts.write_to_fp(fp)
        st.audio(fp.getvalue(), format="audio/mp3")
    except Exception:
        pass

def generate_smart_image(prompt_en):
    hf_token = None
    try:
        if "HF_TOKEN" in st.secrets:
            hf_token = st.secrets["HF_TOKEN"]
    except Exception:
        pass

    if hf_token:
        try:
            hf_u = "https://huggingface.co"
            r = requests.post(hf_u, headers={"Authorization": f"Bearer {hf_token}"}, json={"inputs": prompt_en}, timeout=45)
            if r.status_code == 200 and len(r.content) > 2000:
                return r.content, None
        except Exception:
            pass

    try:
        res_img = client.models.generate_images(model="imagen-3.0-generate-002", prompt=prompt_en, config=types.GenerateImagesConfig(number_of_images=1))
        if res_img.generated_images:
            return res_img.generated_images[0].image.image_bytes, None
    except Exception:
        pass

    encoded = urllib.parse.quote(prompt_en[:250])
    seed = random.randint(1, 999999)
    direct_url = f"https://pollinations.ai{encoded}?width=1024&height=1024&seed={seed}&nologo=true"
    try:
        r = requests.get(direct_url, headers={"User-Agent": "Mozilla/5.0"}, timeout=35)
        if r.status_code == 200 and len(r.content) > 2500:
            return r.content, direct_url
    except Exception:
        pass
    return None, direct_url
if "messages" not in st.session_state:
    st.session_state.messages = []
if "is_boss" not in st.session_state:
    st.session_state.is_boss = False

boss_badge = "👑 BOSS MODE ON" if st.session_state.is_boss else f"Developed by {MERA_NAAM}"
st.markdown(f'<div class="google-header"><h1 class="google-title">✨ Lalit Sahu AI</h1><div class="dev-pill">{boss_badge}</div></div>', unsafe_allow_html=True)

col1, col2 = st.columns([1, 1])
with col1:
    voice_on = st.checkbox("🔊 Voice Reply", value=False)
with col2:
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

uploaded_file = st.file_uploader("📸 Photo Upload Karein (Edit ya Sawal ke liye)", type=["jpg", "jpeg", "png"])
active_image = Image.open(uploaded_file) if uploaded_file else None
if active_image:
    st.image(active_image, width=180, caption="Uploaded Photo")

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])
if actual_request := st.chat_input("Jarvis se coding karwayein, sawal poochhein ya photo banwayein..."):
    st.session_state.messages.append({"role": "user", "content": actual_request})
    with st.chat_message("user"):
        st.markdown(actual_request)

    sawal = actual_request.lower().strip()
    with st.chat_message("assistant"):
        jawab = ""
        if SECRET_CODE in sawal:
            st.session_state.is_boss = True
            jawab = f"👑 Welcome back Boss **{MERA_NAAM}**! Boss Mode activate ho gaya hai."
            st.markdown(jawab)
            st.session_state.messages.append({"role": "assistant", "content": jawab})
        elif any(w in sawal for w in ["kisne banaya", "kaun banaya", "who made you", "developer"]):
            jawab = f"Mujhe **{MERA_NAAM}** ({MERA_STATE}) ne develop kiya hai! Wahi mere asli maalik hain."
            st.markdown(jawab)
            st.session_state.messages.append({"role": "assistant", "content": jawab})
        else:
            with st.spinner("Jarvis kaam kar raha hai..."):
                try:
                    check = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=f"Does user want to generate or edit an image/photo (NOT writing code)? Reply ONLY YES or NO. Message: {actual_request}"
                    )
                    is_img = "YES" in check.text.upper()
                except Exception:
                    is_img = False

                if is_img:
                    try:
                        p_res = client.models.generate_content(
                            model="gemini-3.5-flash-lite",
                            contents=[active_image, f"Write a 35-word detailed English image prompt with 8K realistic lighting. Output ONLY prompt: {actual_request}"] if active_image else f"Write a 35-word detailed English image prompt with 8K realistic lighting. Output ONLY prompt: {actual_request}"
                        )
                        img_bytes, direct_url = generate_smart_image(p_res.text.strip())
                        if img_bytes:
                            st.image(Image.open(BytesIO(img_bytes)), caption="✨ Lalit Sahu AI 4K Studio")
                            st.download_button("⬇️ Download HD Photo", data=img_bytes, file_name="lalit_ai_4k.png", mime="image/png")
                            jawab = "Boss, aapki 4K photo taiyar hai!" if st.session_state.is_boss else "Aapki 4K photo taiyar hai!"
                        elif direct_url:
                            st.image(direct_url, caption="✨ Lalit Sahu AI Studio")
                            jawab = "Boss, aapki photo taiyar hai!" if st.session_state.is_boss else "Aapki photo taiyar hai!"
                        else:
                            jawab = "Photo server abhi busy hai, thodi der baad try karein."
                            st.warning(jawab)
                    except Exception as e:
                        jawab = f"Photo error: {e}"
                        st.error(jawab)
                    st.session_state.messages.append({"role": "assistant", "content": jawab})
                else:
                    hist = "\n".join([f"{'User' if m['role']=='user' else 'Jarvis'}: {m['content']}" for m in st.session_state.messages[-8:-1]])
                    full_q = f"History:\n{hist}\n\nUser: {actual_request}" if hist else actual_request
                    contents = [active_image, full_q] if active_image is not None else [full_q]
                    boss_msg = f"User tumhara maalik {MERA_NAAM} ({MERA_STATE}) hai, use Boss keh kar baat karna." if st.session_state.is_boss else f"Tumhe {MERA_NAAM} ({MERA_STATE}) ne banaya hai."
                    sys_p = f"Tumhara naam Jarvis hai. {boss_msg} Hamesha Hinglish mein dostana aur saaf jawab do. Coding maangne par poora working code block mein do."
                    try:
                        res = client.models.generate_content(model="gemini-3.5-flash", contents=[sys_p] + contents)
                        jawab = res.text
                        st.markdown(jawab)
                        st.session_state.messages.append({"role": "assistant", "content": jawab})
                    except Exception as e:
                        st.error(f"Asli Error: {e}")

        if voice_on and jawab:
            speak_direct(jawab)
