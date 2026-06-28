import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

def handle_translation():
    input_text = text_entry.get("1.0", tk.END).strip()
    if not input_text:
        messagebox.showwarning("Input Error", "Please enter some text to translate.")
        return
    source_lang = src_lang_combo.get().lower()
    target_lang = dest_lang_combo.get().lower()
    lang_mapping = {"english": "en", "spanish": "es", "french": "fr", "german": "de", "hindi": "hi"}
    src_code = lang_mapping.get(source_lang, "auto")
    tgt_code = lang_mapping.get(target_lang, "es")
    try:
        translated = GoogleTranslator(source=src_code, target=tgt_code).translate(input_text)
        output_entry.delete("1.0", tk.END)
        output_entry.insert(tk.END, translated)
    except Exception as e:
        messagebox.showerror("Translation Error", f"An error occurred: {str(e)}")

root = tk.Tk()
root.title("CodeAlpha Language Translator")
root.geometry("450x450")
tk.Label(root, text="Language Translation Tool", font=("Arial", 14, "bold")).pack(pady=10)
lang_frame = tk.Frame(root)
lang_frame.pack(pady=5)
tk.Label(lang_frame, text="From:").grid(row=0, column=0, padx=5)
src_lang_combo = ttk.Combobox(lang_frame, values=["English", "Spanish", "French", "German", "Hindi"], width=10)
src_lang_combo.set("English")
src_lang_combo.grid(row=0, column=1, padx=5)
tk.Label(lang_frame, text="To:").grid(row=0, column=2, padx=5)
dest_lang_combo = ttk.Combobox(lang_frame, values=["English", "Spanish", "French", "German", "Hindi"], width=10)
dest_lang_combo.set("Spanish")
dest_lang_combo.grid(row=0, column=3, padx=5)
tk.Label(root, text="Enter Text:").pack(anchor="w", padx=20)
text_entry = tk.Text(root, height=5, width=50)
text_entry.pack(padx=20, pady=5)
translate_btn = tk.Button(root, text="Translate", command=handle_translation, bg="#4CAF50", fg="white", font=("Arial", 11, "bold"))
translate_btn.pack(pady=10)
tk.Label(root, text="Translated Text:").pack(anchor="w", padx=20)
output_entry = tk.Text(root, height=5, width=50)
output_entry.pack(padx=20, pady=5)
root.mainloop()