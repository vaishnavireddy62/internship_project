import tkinter as tk
from tkinter import messagebox
from deep_translator import GoogleTranslator
from datetime import datetime

# Function to handle translation
def translate_word():
    word = input_var.get().strip()

    if not word.isalpha():
        messagebox.showerror("Error", "Please enter a valid English word.")
        return

    first_letter = word[0].lower()
    current_time = datetime.now().time()

    # Check if word starts with a vowel
    if first_letter in ['a', 'e', 'i', 'o', 'u']:
        # Allow only between 9 PM and 10 PM
        if current_time.hour == 21:  # 21 means 9 PM
            translated = GoogleTranslator(source='en', target='hi').translate(word)
            output_var.set(translated)
        else:
            messagebox.showerror("Error", "This word starts with a vowel. Please provide another word.")
            output_var.set("")
    else:
        # Normal translation for consonant-starting words
        translated = GoogleTranslator(source='en', target='hi').translate(word)
        output_var.set(translated)

# GUI setup
root = tk.Tk()
root.title("Logic Building Translator")

tk.Label(root, text="Enter English Word:").pack(pady=5)
input_var = tk.StringVar()
tk.Entry(root, textvariable=input_var).pack(pady=5)

tk.Button(root, text="Translate", command=translate_word).pack(pady=10)

tk.Label(root, text="Hindi Translation:").pack()
output_var = tk.StringVar()
tk.Label(root, textvariable=output_var, wraplength=300).pack(pady=5)

root.mainloop()
