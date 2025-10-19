import streamlit as st
import pyttsx3
import speech_recognition as sr
import tempfile

# --------------------- Functions ---------------------

def list_voices():
    """Returns all available voices"""
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    voice_list = [f"{i}: {v.name}" for i, v in enumerate(voices)]
    engine.stop()
    return voices, voice_list

def speak_text(text, voice_index=0, speed=150, save=False):
    """Convert text to speech and optionally save as audio"""
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[voice_index].id)
    engine.setProperty('rate', speed)

    if save:
        # Save as WAV (pyttsx3 supports it reliably)
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmpfile:
            temp_filename = tmpfile.name

        engine.save_to_file(text, temp_filename)
        engine.runAndWait()  # ensures file is fully written
        engine.stop()
        return temp_filename
    else:
        engine.say(text)
        engine.runAndWait()
        engine.stop()
        return None

def recognize_speech():
    """Record and convert speech to text"""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("🎤 Listening... Speak now!")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        return text
    except sr.UnknownValueError:
        st.error("❌ Sorry, could not understand your speech.")
    except sr.RequestError:
        st.error("⚠️ Google Speech Recognition service unavailable.")
    return None

# --------------------- Streamlit UI ---------------------

st.set_page_config(page_title="AudioBridge", page_icon="🤖", layout="centered")

st.title("🤖 AudioBridge")
st.markdown("### Text-to-Speech + Speech-to-Text Assistant by **Ishika Jindal**")

voices, voice_list = list_voices()
voice_index = st.selectbox("🎙️ Choose a Voice", range(len(voice_list)), format_func=lambda i: voice_list[i])
speed = st.slider("⚡ Speech Speed", 100, 250, 150)

input_method = st.radio("Choose Input Method", ["Type Text", "Speak Using Mic"])

text_input = ""
if input_method == "Type Text":
    text_input = st.text_area("Enter text to speak:")
elif st.button("🎤 Speak Now"):
    text_input = recognize_speech()

if text_input:
    st.success(f"✅ You said: {text_input}")

    save_audio = st.checkbox("💾 Save Speech to File", value=False)

    if st.button("🔊 Speak"):
        audio_file = speak_text(text_input, voice_index, speed, save_audio)
        if audio_file:
            st.audio(audio_file, format="audio/wav")
            st.success("✅ Audio saved successfully!")

st.markdown("---")
st.caption("© 2025 Ishika Jindal | Built with ❤️ using Streamlit")


#python -m streamlit run app2.py
