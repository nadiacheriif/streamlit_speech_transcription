import streamlit as st
import speech_recognition as sr
import os
from datetime import datetime

def transcribe_speech(api_choice, language_code):
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("Speak now...")
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
            st.info("Transcribing...")

            if api_choice == "Google":
                return recognizer.recognize_google(audio, language=language_code)
            elif api_choice == "Sphinx":
                return recognizer.recognize_sphinx(audio, language=language_code)
            else:
                return "Selected API not supported."
        except sr.UnknownValueError:
            return "Could not understand the audio."
        except sr.RequestError as e:
            return f"API Request error: {e}"
        except sr.WaitTimeoutError:
            return "Listening timed out while waiting for phrase to start."
        except Exception as e:
            return f"An unexpected error occurred: {str(e)}"

def save_to_file(text):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"transcription_{timestamp}.txt"
    with open(filename, "w", encoding='utf-8') as file:
        file.write(text)
    return filename

def main():
    st.title("🗣️ Speech Recognition App")

    st.markdown("### 1. Select Speech Recognition API")
    api_choice = st.selectbox("Choose API", ["Google", "Sphinx (Offline)"])

    st.markdown("### 2. Select Language")
    language = st.selectbox("Language", [
        ("English (US)", "en-US"),
        ("French", "fr-FR"),
        ("Spanish", "es-ES"),
        ("German", "de-DE"),
        ("Arabic", "ar-SA"),
    ])
    language_name, language_code = language

    st.markdown("### 3. Start Speaking")

    if st.button("🎙️ Start Recording"):
        text = transcribe_speech(api_choice, language_code)
        st.write("📝 Transcription:")
        st.success(text)

        if text and not text.startswith("Sorry"):
            if st.button("💾 Save to File"):
                filename = save_to_file(text)
                st.success(f"Saved to {filename}")
                with open(filename, "r", encoding='utf-8') as file:
                    st.download_button("Download Transcription", file, file_name=filename)

if __name__ == "__main__":
    main()
