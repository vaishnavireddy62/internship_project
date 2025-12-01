import tkinter as tk
from tkinter import filedialog, messagebox
import cv2
import pytesseract
from PIL import Image
from langdetect import detect
from deep_translator import GoogleTranslator


# Path to Tesseract executable (change if different in your system)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_and_translate():
    file_path = filedialog.askopenfilename(
        filetypes=[("Image files", "*.jpg;*.jpeg;*.png"), ("Video files", "*.mp4;*.avi")]
    )

    if not file_path:
        return

    extracted_text = ""

    if file_path.lower().endswith((".jpg", ".jpeg", ".png")):
        # Process image
        img = cv2.imread(file_path)
        extracted_text = pytesseract.image_to_string(img)
    else:
        # Process video (take first frame)
        cap = cv2.VideoCapture(file_path)
        ret, frame = cap.read()
        cap.release()
        if ret:
            extracted_text = pytesseract.image_to_string(frame)

    extracted_text = extracted_text.strip()

    if not extracted_text:
        messagebox.showinfo("Result", "No text found in image/video.")
        return

    try:
        lang = detect(extracted_text)
    except:
        lang = "unknown"

    if lang != "en":
        messagebox.showinfo("Result", "Non-English text detected. Skipping translation.")
        output_var.set("")
        return

    translator = GoogleTranslator(source='en', target='hi')  
    translated = translator.translate(extracted_text)


    # Show results
    input_var.set(extracted_text)
    output_var.set(translated)


# GUI
root = tk.Tk()
root.title("Image/Video Translator")

tk.Button(root, text="Upload Image/Video", command=extract_and_translate).pack(pady=10)

tk.Label(root, text="Extracted English Text:").pack()
input_var = tk.StringVar()
tk.Label(root, textvariable=input_var, wraplength=400).pack()

tk.Label(root, text="Translated Text (Hindi):").pack()
output_var = tk.StringVar()
tk.Label(root, textvariable=output_var, wraplength=400).pack()

root.mainloop()
