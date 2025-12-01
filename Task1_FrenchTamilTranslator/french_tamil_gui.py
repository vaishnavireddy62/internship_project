import tkinter as tk
from tkinter import messagebox

# French → Tamil dictionary (only 5-letter words)
french_to_tamil = {
    "arbre": "மரம்",
    "pomme": "ஆப்பிள்",
    "livre": "புத்தகம்",
    "fleur": "மலர்",
    "coeur": "இதயம்"
}

# Function to translate
def translate():
    word = entry.get().strip().lower()
    
    if len(word) == 5:  # Only allow 5-letter words
        if word in french_to_tamil:
            output_label.config(text=f"தமிழ்: {french_to_tamil[word]}")
        else:
            output_label.config(text="❌ Translation not found")
    else:
        messagebox.showwarning("Invalid Input", "Only 5-letter French words are allowed.")

# GUI setup
root = tk.Tk()
root.title("French → Tamil Translator")
root.geometry("450x250")
root.config(bg="#f4f4f9")

# Heading
tk.Label(root, text="French → Tamil Translator (5-letter words only)",
         font=("Arial", 14, "bold"), bg="#f4f4f9", fg="#2c3e50").pack(pady=15)

# Input label + box
tk.Label(root, text="Enter a 5-letter French word:", 
         font=("Arial", 12), bg="#f4f4f9").pack(pady=5)
entry = tk.Entry(root, font=("Arial", 14), justify="center")
entry.pack(pady=5)

# Translate button
translate_btn = tk.Button(root, text="Translate", command=translate,
                          font=("Arial", 12, "bold"), bg="#3498db", fg="white", relief="raised")
translate_btn.pack(pady=10)

# Output label
output_label = tk.Label(root, text="", font=("Arial", 16, "bold"), fg="green", bg="#f4f4f9")
output_label.pack(pady=15)

root.mainloop()
