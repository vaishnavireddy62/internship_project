import tkinter as tk
from tkinter import messagebox
import joblib
import re

# Count only letters
def count_letters(s):
    return len(re.findall(r'[A-Za-z]', s))

# Load artifacts
vectorizer = joblib.load("vectorizer.joblib")
model = joblib.load("model.joblib")
translations = joblib.load("translations.joblib")

def translate():
    text = entry.get().strip().lower()

    # Rule: must be >=10 letters
    if count_letters(text) < 10:
        messagebox.showinfo("Invalid input", "Upload again.")
        french_var.set("")
        hindi_var.set("")
        return

    X_test = vectorizer.transform([text])
    pred_idx = model.predict(X_test)[0]

    french_word = translations.loc[pred_idx, "French"]
    hindi_word = translations.loc[pred_idx, "Hindi"]

    french_var.set(french_word)
    hindi_var.set(hindi_word)

# GUI
root = tk.Tk()
root.title("Dual Translator (English → French & Hindi)")

tk.Label(root, text="Enter English word/line (10+ letters):").pack(pady=5)
entry = tk.Entry(root, width=40)
entry.pack(pady=5)

tk.Button(root, text="Translate", command=translate).pack(pady=10)

french_var = tk.StringVar()
hindi_var = tk.StringVar()

tk.Label(root, text="French:").pack()
tk.Label(root, textvariable=french_var).pack()

tk.Label(root, text="Hindi:").pack()
tk.Label(root, textvariable=hindi_var).pack()

root.mainloop()
