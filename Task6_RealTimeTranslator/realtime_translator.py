import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
import os
from deep_translator import GoogleTranslator

recognizer = sr.Recognizer()

def listen_and_translate(src_lang, target_lang):
    with sr.Microphone() as source:
        print(f"🎤 Speak in {src_lang}...")
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio, language=src_lang)
        print(f"📝 You said: {text}")

        translated = GoogleTranslator(source=src_lang.split("-")[0], target=target_lang.split("-")[0]).translate(text)
        print(f"🌍 Translated: {translated}")

        # Convert translation to speech
        tts = gTTS(text=translated, lang=target_lang.split("-")[0])
        filename = "output.mp3"
        tts.save(filename)
        playsound(filename)
        os.remove(filename)

    except sr.UnknownValueError:
        print("❌ Could not understand audio. Please try again.")
    except sr.RequestError:
        print("⚠️ Could not request results from Google Speech Recognition.")

def start_conversation():
    while True:
        print("\n--- Spanish Speaker (es) talking to English Speaker (en) ---")
        listen_and_translate("es-ES", "en-US")  # Spanish → English

        print("\n--- English Speaker (en) talking to Spanish Speaker (es) ---")
        listen_and_translate("en-US", "es-ES")  # English → Spanish

# Run the translator
if __name__ == "__main__":
    start_conversation()
