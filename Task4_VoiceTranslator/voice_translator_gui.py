import tkinter as tk
from tkinter import messagebox
import sounddevice as sd
import numpy as np
import speech_recognition as sr
from deep_translator import GoogleTranslator
import datetime

# Recording settings
DURATION = 5   # seconds to record
SAMPLERATE = 16000  # standard for speech

recognizer = sr.Recognizer()

def is_time_allowed():
    now = datetime.datetime.now().time()
    start = datetime.time(21, 30)  # 9:30 PM
    end = datetime.time(22, 0)     # 10:00 PM
    return start <= now <= end

def record_and_translate():
    if not is_time_allowed():
        messagebox.showinfo("Resting", "Taking rest, see you tomorrow!")
        return

    messagebox.showinfo("Recording", "Speak now... Recording for 5 seconds!")

    # Record audio
    audio_data = sd.rec(int(DURATION * SAMPLERATE), samplerate=SAMPLERATE, channels=1, dtype='int16')
    sd.wait()

    # Convert to AudioData for SpeechRecognition
    audio_np = np.squeeze(audio_data)
    audio_bytes = audio_np.tobytes()
    audio = sr.AudioData(audio_bytes, SAMPLERATE, 2)

    try:
        text = recognizer.recognize_google(audio, language="en-US")
    except sr.UnknownValueError:
        messagebox.showwarning("Error", "Could not understand audio, please repeat.")
        return
    except sr.RequestError:
        messagebox.showerror("Error", "Speech Recognition service error.")
        return

    # Translate English → Hindi
    translated = GoogleTranslator(source="en", target="hi").translate(text)

    input_var.set(text)
    output_var.set(translated)


# GUI
root = tk.Tk()
root.title("Voice Translator")

tk.Button(root, text="Record & Translate", command=record_and_translate).pack(pady=10)

tk.Label(root, text="Recognized English Text:").pack()
input_var = tk.StringVar()
tk.Label(root, textvariable=input_var, wraplength=400).pack()

tk.Label(root, text="Translated Hindi Text:").pack()
output_var = tk.StringVar()
tk.Label(root, textvariable=output_var, wraplength=400).pack()

root.mainloop()
