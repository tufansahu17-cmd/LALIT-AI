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
st.set_page_config(page_title="Lalit Sahu AI", page_icon="✨", layout="centered", initial_sidebar_state="collapsed")
def speak_direct(text_to_speak):
    clean_text = text_to_speak.replace("*", "").replace("#", "").replace("✨", "").replace("👑", "").replace("\n", " ")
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
    if "HF_TOKEN" in st.secrets:
        try:
            hf_u = "https://huggingface.co" + "/hf-inference/models/black-forest-labs/FLUX.1-schnell"
            r = requests.post(hf_u, headers={"Authorization": f"Bearer {st.secrets['HF_TOKEN']}"}, json={"inputs": prompt_en}, timeout=55)
            if r.status_code == 200 and len(r.content) > 2000:
                return r.content
        except Exception:
            pass
    encoded = urllib.parse.quote(prompt_en[:280])
    try:
        p_u = "https://pollinations.ai" + "/prompt/" + encoded + f"?width=1024&height=1024&seed={random.randint(1,99999)}&nologo=true&model=flux"
        r = requests.get(p_u, headers={"User-Agent": "Mozilla/5.0"}, timeout=45)
        if r.status_code == 200 and "image" in r.headers.get("Content-Type", "") and len(r.content) > 2000:
            return r.content
    except Exception:
        pass
    return None
def speak_direct(text_to_speak):
    clean_text = text_to_speak.replace("*", "").replace("#", "").replace("✨", "").replace("👑", "").replace("\n", " ")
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
    if "HF_TOKEN" in st.secrets:
        try:
            hf_u = "https://huggingface.co" + "/hf-inference/models/black-forest-labs/FLUX.1-schnell"
            r = requests.post(hf_u, headers={"Authorization": f"Bearer {st.secrets['HF_TOKEN']}"}, json={"inputs": prompt_en}, timeout=55)
            if r.status_code == 200 and len(r.content) > 2000:
                return r.content
        except Exception:
            pass
    encoded = urllib.parse.quote(prompt_en[:280])
    try:
        p_u = "https://pollinations.ai" + "/prompt/" + encoded + f"?width=1024&height=1024&seed={random.randint(1,99999)}&nologo=true&model=flux"
        r = requests.get(p_u, headers={"User-Agent": "Mozilla/5.0"}, timeout=45)
        if r.status_code == 200 and "image" in r.headers.get("Content-Type", "") and len(r.content) > 2000:
            return r.content
    except Exception:
        pass
    return None
st.markdown(f'<div class="google-header"><h1 class="google-title">✨ {MERA_NAAM} AI</h1><div class="dev-pill">Developed by {MERA_NAAM} • {MERA_STATE}</div></div>', unsafe_allow_html=True)

for k, v in [("show_camera", False), ("messages", []), ("last_image", None), ("is_boss", False)]:
    if k not in st.session_state:
        st.session_state[k] = v

c1, c2, c3 = st.columns([1.2, 1.2, 0.8])
with c1:
    if st.button("📸 Camera"):
        st.session_state.show_camera = not st.session_state.show_camera
with c2:
    voice_on = st.toggle("🔊 Awaaz", value=True)
with c3:
    if st.button("🗑️ Clear"):
        st.session_state.messages, st.session_state.last_image, st.session_state.show_camera, st.session_state.is_boss = [], None, False, False
        st.rerun()

camera_photo = st.camera_input("📸 Photo khinchein") if st.session_state.show_camera else None

for msg in st.session_state.messages:
    av = "👑" if (msg["role"] == "user" and st.session_state.is_boss) else ("🧑" if msg["role"] == "user" else "✨")
    with st.chat_message(msg["role"], avatar=av):
        st.markdown(msg["content"])

user_input = st.chat_input("Ask Lalit Sahu AI...", accept_file=True, file_type=["jpg", "jpeg", "png"], accept_audio=True)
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
            with st.spinner("🎙️ Sun raha hoon..."):
                t_res = client.models.generate_content(
                    model="gemini-2.5-flash-lite",
                    contents=[types.Part.from_bytes(data=audio_file.getvalue(), mime_type="audio/wav"), "Transcribe exactly what user said in Hindi/Hinglish text only."]
                )
                actual_request = t_res.text.strip()
                st.caption(f"🗣️ Aapne kaha: *{actual_request}*")
        sawal = actual_request.lower()
        jawab = ""
        claims_boss = any(w in sawal for w in ["malik", "maalik", "owner", "boss", "maine banaya", "main lalit"])
        refers_old = any(w in sawal for w in ["is photo", "us photo", "jo photo", "pichhli photo", "bheja tha", "wali photo"])
        active_image = image if image is not None else (st.session_state.last_image if refers_old else None)
        wants_photo = any(w in sawal for w in ["photo bana", "image bana", "picture bana", "photo edit", "edit kar", "4k", "16k", "hdr", "ka image", "ki photo", "ka photo"])

        if SECRET_CODE in sawal.replace(" ", ""):
            st.session_state.is_boss = True
            jawab = f"👑 Pranam Boss **{MERA_NAAM}**! Secret code verify ho gaya hai. Bataiye Boss, kya hukum hai?"
            st.markdown(jawab)
            st.session_state.messages.append({"role": "assistant", "content": jawab})
        elif claims_boss and not st.session_state.is_boss:
            jawab = f"Mere asli maalik sirf **{MERA_NAAM}** ({MERA_STATE}) hain! Agar aap hi hain toh secret code bataiye! 😎"
            st.markdown(jawab)
            st.session_state.messages.append({"role": "assistant", "content": jawab})
        elif any(w in sawal for w in ["kisne banaya", "kaun banaya", "who made you", "developer"]):
            jawab = f"Mujhe **{MERA_NAAM}** ({MERA_STATE}) ne develop kiya hai! Wahi mere asli maalik hain."
            st.markdown(jawab)
            st.session_state.messages.append({"role": "assistant", "content": jawab})
        elif wants_photo:
            with st.spinner("✨ 4K HD Photo taiyar ho rahi hai..."):
                rules = "Convert to a 40-word English prompt for FLUX.1 image AI. Specify exact gender, attire, pose. For Hindu deities like Shri Ram describe majestic male warrior god with golden crown mukut, tilak, bow and arrow, divine aura, 8K DSLR realistic. Output ONLY English prompt."
                q_in = [active_image, f"{rules} Edit this person: {actual_request}"] if active_image is not None else f"{rules} Request: {actual_request}"
                p_res = client.models.generate_content(model="gemini-2.5-flash-lite", contents=q_in)
                img_bytes = generate_smart_image(p_res.text.strip())
                if img_bytes:
                    st.image(Image.open(BytesIO(img_bytes)), caption="✨ Lalit Sahu AI 4K Studio")
                    st.download_button("⬇️ Download HD Photo", data=img_bytes, file_name="lalit_ai_4k.png", mime="image/png")
                    jawab = "Boss, aapki 4K photo taiyar hai!" if st.session_state.is_boss else "Aapki 4K photo taiyar hai!"
                else:
                    jawab = "Photo server abhi busy hai, 10 second baad dubara try karein."
                    st.warning(jawab)
                st.session_state.messages.append({"role": "assistant", "content": jawab})
        else:
            with st.spinner("Soch raha hoon..."):
                hist = "\n".join([f"{'User' if m['role']=='user' else 'Jarvis'}: {m['content']}" for m in st.session_state.messages[-8:-1]])
                full_q = f"History:\n{hist}\nUser: {actual_request}" if hist else actual_request
                contents = [active_image, full_q] if active_image is not None else [full_q]
                boss_msg = f"User tumhara asli maalik {MERA_NAAM} ({MERA_STATE}) hai, use izzat se 'Boss' keh kar baat karna." if st.session_state.is_boss else f"Tumhe {MERA_NAAM} ({MERA_STATE}) ne develop kiya hai."
                             
                    try:
                    res = client.models.generate_content(model="gemini-2.5-flash-lite", contents=[f"Tumhara naam Jarvis hai. {boss_msg} Hamesha Hinglish mein dostana aur saaf jawab dena."] + contents)
                    jawab = res.text
                    st.markdown(jawab)
                    st.session_state.messages.append({"role": "assistant", "content": jawab})
                except Exception as e:
                    st.error(f"Asli Error: {e}")


        if voice_on and jawab:
            speak_direct(jawab)

                
